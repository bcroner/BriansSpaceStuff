# Works out the drive waveform. Plain Python, so it runs on the Pico and on a computer.
import cmath
import math

N = 256                                  # samples in one cycle
TURNS = 32
MODES = ("up", "down", "standing")
_TURN = [cmath.exp(-2j*math.pi*(n+.5)/N) for n in range(N)]


class DriveError(ValueError):
    pass


def currents(mode, amps):
    """Wanted current in chains A, B, C as complex rms amps."""
    if mode == "up":
        return [amps*cmath.exp(-1j*math.pi/3*k) for k in range(3)]
    if mode == "down":
        return [amps*cmath.exp(1j*math.pi/3*k) for k in range(3)]
    if mode == "standing":               # same total heat, but the wave goes nowhere
        a = amps*math.sqrt(1.5)
        return [complex(a), 0j, complex(-a)]
    raise DriveError("unknown mode: " + str(mode))


def voltages(mode, amps, z):
    i = currents(mode, amps)
    return [sum(z[r][c]*i[c] for c in range(3)) for r in range(3)]


def table(volts, vbat):
    """One cycle for the three drivers as 256 bytes. Bits: DIR, PWM for A, B, C, then trigger."""
    top = 4/math.pi/math.sqrt(2)*vbat    # most rms a full bridge can give
    shape = []
    for v in volts:
        m = abs(v)
        if m > top:
            raise DriveError("needs %.1f V rms, battery allows %.1f" % (m, top))
        shape.append((2*math.asin(m/top), cmath.phase(v) if m else 0.0))
    # Only the timing between drivers matters, so the whole cycle may be turned. Pick the turn
    # that ends in a natural gap and rounds the pulses best.
    best = None
    for step in range(TURNS):
        turn = 2*math.pi*step/TURNS
        out = _cycle([(w, p+turn) for w, p in shape])
        err = 0.0
        for k, v in enumerate(volts):
            err += abs(played(out, k, vbat)-v*cmath.exp(1j*turn))
        if best is None or err < best[0]:
            best = (err, out)
    if best[0] > 1.0:
        raise DriveError("cannot shape this wave closely enough")
    return best[1]


def _cycle(shape):
    """Each driver gets one positive and one negative pulse, centred on its own timing."""
    out = bytearray(N)
    for n in range(N//2):
        out[n] = 0x40
    for k, (width, ph) in enumerate(shape):
        half = width/2*N/(2*math.pi)
        for mid, positive in ((-ph, True), (math.pi-ph, False)):
            c = mid*N/(2*math.pi)-.5
            for n in range(int(math.ceil(c-N/4)), int(math.ceil(c+N/4))):
                if positive:
                    out[n % N] |= 1 << (2*k)
                if abs(n-c) < half:
                    out[n % N] |= 2 << (2*k)
    out[N-1] &= 0x55                     # the wave always ends with every driver off
    return out


def played(tab, k, vbat):
    """What driver k really puts out at the wave frequency, as complex rms volts."""
    tot = 0j
    for n in range(N):
        b = tab[n] >> (2*k)
        if b & 2:
            tot += _TURN[n] if b & 1 else -_TURN[n]
    return tot*vbat*2/N/math.sqrt(2)
