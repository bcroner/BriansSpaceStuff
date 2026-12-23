#!/usr/bin/env python3
"""Checks the engine code without any hardware. Run: python3 tests/test_step_a.py"""
import cmath
import math
import os
import random
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path[:0] = [os.path.join(ROOT, "firmware"), os.path.join(ROOT, "tools")]
import analyse  # noqa: E402
import config as cfg  # noqa: E402
import log_scale  # noqa: E402
import plan  # noqa: E402
import waves  # noqa: E402


def solve(z, v):
    m = [list(r)+[x] for r, x in zip(z, v)]
    for i in range(3):
        p = max(range(i, 3), key=lambda r: abs(m[r][i]))
        m[i], m[p] = m[p], m[i]
        for r in range(3):
            if r != i:
                q = m[r][i]/m[i][i]
                m[r] = [a-q*b for a, b in zip(m[r], m[i])]
    return [m[i][3]/m[i][i] for i in range(3)]


def test_waves():
    for mode in waves.MODES:
        for frac in (.2, .5, 1):
            want = waves.voltages(mode, cfg.AMPS*frac, cfg.Z)
            tab = waves.table(want, cfg.VBAT_NOMINAL)
            got = [waves.played(tab, k, cfg.VBAT_NOMINAL) for k in range(3)]
            lead = max(range(3), key=lambda k: abs(want[k]))
            turn = cmath.exp(1j*(cmath.phase(want[lead])-cmath.phase(got[lead])))
            got = [g*turn for g in got]
            for w, g in zip(want, got):
                assert abs(w-g) < .35, (mode, frac, w, g)
            assert tab[-1] & 0b101010 == 0, "last sample must switch every driver off"
            i = solve(cfg.Z, got)
            for a, b in zip(waves.currents(mode, cfg.AMPS*frac), i):
                assert abs(a-b) < .05*cfg.AMPS*frac+.35, (mode, frac, a, b)
    assert max(waves.table([0j]*3, 25)) & 0b101010 == 0


def test_direction():
    """'up' must fire plate 1, then 2, then 3, a sixth of a cycle apart."""
    a, b, c = (cmath.phase(x) for x in waves.currents("up", 1))
    assert a > b > c and abs((a-b)-math.pi/3) < 1e-9
    heat = [sum(abs(x)**2 for x in waves.currents(m, 15)) for m in waves.MODES]
    assert max(heat)-min(heat) < 1e-6


def test_limits():
    try:
        waves.table([40+0j, 0j, 0j], 25.6)
    except waves.DriveError:
        return
    raise AssertionError("must refuse a voltage the battery cannot give")


def test_shuffle():
    first = {m: 0 for m in waves.MODES}
    for _ in range(3000):
        o = plan.shuffled(10, os.urandom)
        assert all(o.count(m) == 10 for m in waves.MODES)
        first[o[0]] += 1
    assert all(850 < v < 1150 for v in first.values()), first
    assert plan.seal(o, "x") != plan.seal(o[::-1], "x")


def test_scale_lines():
    assert log_scale.grams("+  12345.6 g\r\n") == 12345.6
    assert abs(log_scale.grams("ST,GS,+ 12.3456kg")-12345.6) < 1e-6
    assert log_scale.grams("-  0.3 g") == -.3
    assert log_scale.grams("OL") is None


def fake(push, rng, frac=1.0, heat=0.0):
    order = plan.shuffled(10, lambda n: bytes(rng.randrange(256) for _ in range(n)))
    log, scale = [], []
    for k, m in enumerate(order):
        s = 60+k*310+.004
        log.append(dict(run=k+1, start_s=s, seconds=10, fraction=frac, result="ok"))
        for j in range(-60, 60):
            t = s+j/5
            on = 0 <= t-s < 10
            f = {"up": push, "down": -push, "standing": 0}[m]*frac**2
            g = 12000+.02*math.sin(t/900)+(f+heat*(t-s)/10 if on else 0)*min(1, max(0, t-s)/1.5)
            scale.append((t, round((g+rng.gauss(0, .1))*10)/10))
    return log, scale, order


def test_analysis():
    rng = random.Random(1)
    for _ in range(20):
        assert analyse.analyse(*fake(1.37, rng))["pass"], "a real push must pass"
        assert not analyse.analyse(*fake(0, rng))["pass"], "no push must fail"
        assert not analyse.analyse(*fake(-1.37, rng))["pass"], "the wrong direction must fail"
        assert not analyse.analyse(*fake(0, rng, heat=1.4))["pass"], "a heat drift must fail"
        assert analyse.analyse(*fake(0, rng), blank=True)["pass"]
    log, scale, order = fake(1.37, rng)
    log[4]["result"] = "too hot"
    r = analyse.analyse(log, scale, order)
    assert r["dropped"] == [(5, "engine: too hot")] and r["pass"]


def test_session():
    """Runs the Pico program against pretend hardware and a pretend clock."""
    import builtins
    import tempfile
    import types
    now = [0.0]
    log = {"starts": [], "sleep": [], "amps": 10.0}

    class FakePin:
        IN, OUT, PULL_UP = 0, 1, 2

        def __init__(self, n, mode=0, pull=None, value=0):
            self.n, self.v = n, value
            if mode == 0:
                self.v = 0 if n == cfg.PIN_ARM else 1

        def value(self, v=None):
            if v is None:
                return self.v
            self.v = v
            if self.n == cfg.PIN_SLEEP:
                log["sleep"].append(v)

        def toggle(self):
            self.v ^= 1

    class FakeADC:
        def __init__(self, n):
            self.n = n

        def read_u16(self):
            v = {cfg.ADC_VBAT: 25.6/cfg.VBAT_SCALE, cfg.ADC_TEMP: 1.5,
                 cfg.ADC_IBAT: cfg.IBAT_ZERO_V+log["amps"]*cfg.IBAT_V_PER_A}[self.n]
            return int(v/3.3*65535)

    class FakeDMA:
        end = 0

        def pack_ctrl(self, **k):
            return k

        def config(self, read, write, count, ctrl, trigger):
            assert ctrl["ring_size"] == 8 and read % 256 == 0
            self.end = now[0]+count*4/waves.N/cfg.F_HZ*1000
            log["starts"].append((now[0], count))

        def active(self, v=None):
            if v == 0:
                self.end = 0
            return now[0] < self.end

        def close(self):
            pass

    class FakeSM:
        def __init__(self, n, prog, freq, out_base):
            assert freq == cfg.F_HZ*waves.N

        def restart(self): pass
        def active(self, v): pass
        def exec(self, s): pass

    pio = types.SimpleNamespace(OUT_LOW=0, SHIFT_RIGHT=1)
    fake = {
        "machine": types.SimpleNamespace(ADC=FakeADC, Pin=FakePin),
        "rp2": types.SimpleNamespace(PIO=pio, asm_pio=lambda **k: lambda f: f, StateMachine=FakeSM, DMA=FakeDMA),
        "uctypes": types.SimpleNamespace(addressof=lambda b: 4097, bytearray_at=lambda a, n: bytearray(n)),
        "time": types.SimpleNamespace(
            ticks_ms=lambda: int(now[0]), ticks_add=lambda a, b: a+b, ticks_diff=lambda a, b: a-b,
            sleep_ms=lambda ms: now.__setitem__(0, now[0]+ms)),
    }
    old, here, said = {k: sys.modules.get(k) for k in fake}, os.getcwd(), []
    real_print = builtins.print
    try:
        sys.modules.update(fake)
        builtins.print = lambda *a, **k: said.append(" ".join(map(str, a)))
        import main
        with tempfile.TemporaryDirectory() as d:
            os.chdir(d)
            main.session()
            with open("key.txt") as f:
                salt, *order = f.read().split()
            with open("seal.txt") as f:
                assert plan.seal(order, salt) == f.read().strip()
            rows = analyse.read("log.csv")
            assert len(rows) == 30 and all(r["result"] == "ok" for r in rows)
            assert not any(m in line for line in said for m in ("up", "down", "standing")
                           if line.startswith("run")), "must not reveal the order"
            gaps = [float(b["start_s"])-float(a["start_s"]) for a, b in zip(rows, rows[1:])]
            assert all(abs(g-310) < .1 for g in gaps)
            assert all(c == 10*cfg.F_HZ*64 for _, c in log["starts"])
            assert log["sleep"][-1] == 0
            main.session()
            assert "Old results" in said[-1]
            for n in ("key.txt", "seal.txt", "log.csv"):
                os.remove(n)
            log["amps"] = 30.0
            main.session()
            rows = analyse.read("log.csv")
            assert len(rows) == 1 and rows[0]["result"] == "too much current"
            os.chdir(here)
    finally:
        os.chdir(here)
        builtins.print = real_print
        for k, v in old.items():
            sys.modules.pop(k, None)
            if v:
                sys.modules[k] = v


if __name__ == "__main__":
    for name, f in list(globals().items()):
        if name.startswith("test_"):
            f()
            print("ok ", name)
