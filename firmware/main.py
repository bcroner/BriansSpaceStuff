# Step A engine controller for the Raspberry Pi Pico 2 (MicroPython).
# On power-up everything stays off until the arm switch is thrown.
import gc
import math
import os
import time

import rp2
import uctypes
from machine import ADC, Pin

import config as cfg
import plan
import waves

# Drivers off first, before anything else can go wrong.
sleep_pin = Pin(cfg.PIN_SLEEP, Pin.OUT, value=0)
faults = [Pin(p, Pin.IN, Pin.PULL_UP) for p in cfg.PIN_FAULT]
arm = Pin(cfg.PIN_ARM, Pin.IN, Pin.PULL_UP)
led = Pin(cfg.PIN_LED, Pin.OUT, value=0)
adc_v, adc_i, adc_t = ADC(cfg.ADC_VBAT), ADC(cfg.ADC_IBAT), ADC(cfg.ADC_TEMP)

KEY, SEAL, LOG = "key.txt", "seal.txt", "log.csv"


@rp2.asm_pio(out_init=(rp2.PIO.OUT_LOW,)*8, out_shiftdir=rp2.PIO.SHIFT_RIGHT,
             autopull=True, pull_thresh=32)
def player():
    out(pins, 8)


def volts(adc):
    return adc.read_u16()*3.3/65535


def battery_volts():
    return volts(adc_v)*cfg.VBAT_SCALE


def battery_amps():
    return (volts(adc_i)-cfg.IBAT_ZERO_V)/cfg.IBAT_V_PER_A


def plate_temp():
    v = volts(adc_t)
    if v < 0.05 or v > 3.25:
        return 999.0                     # broken or missing sensor counts as too hot
    r = cfg.THERM_PULLUP*v/(3.3-v)
    return 1/(1/298.15+math.log(r/cfg.THERM_R0)/cfg.THERM_BETA)-273.15


def problem(running):
    if arm.value():
        return "disarmed"
    if any(not f.value() for f in faults):
        return "driver fault"
    if battery_volts() < cfg.VBAT_MIN:
        return "battery low"
    if running and battery_amps() > cfg.IBAT_MAX:
        return "too much current"
    if plate_temp() > cfg.TEMP_MAX:
        return "too hot"
    return None


class Player:
    """Plays one cycle over and over from memory. The hardware counts the cycles and stops by
    itself, and the last sample is always 'drivers off', so a software crash cannot leave them on."""

    def __init__(self):
        raw = bytearray(waves.N*2)
        base = uctypes.addressof(raw)
        self.keep = raw
        self.addr = (base+waves.N-1) & ~(waves.N-1)
        self.buf = uctypes.bytearray_at(self.addr, waves.N)
        # 8 pins are written, GP0 to GP7. GP7 is left unconnected.
        self.sm = rp2.StateMachine(0, player, freq=cfg.F_HZ*waves.N, out_base=Pin(cfg.FIRST_PIN))
        self.dma = rp2.DMA()

    def start(self, tab, seconds):
        self.buf[:] = tab
        ctrl = self.dma.pack_ctrl(size=2, inc_write=False, ring_size=8, ring_sel=False, treq_sel=0)
        words = int(seconds*cfg.F_HZ)*waves.N//4
        self.sm.restart()
        self.dma.config(read=self.addr, write=self.sm, count=words, ctrl=ctrl, trigger=True)
        sleep_pin.value(1)
        time.sleep_ms(2)
        self.sm.active(1)

    def busy(self):
        return self.dma.active()

    def stop(self):
        sleep_pin.value(0)
        self.dma.active(0)
        self.sm.active(0)
        self.sm.exec("mov(pins, null)")

    def close(self):
        self.stop()
        self.dma.close()


def run(player_, tab, seconds):
    """One run. Returns (why it stopped, mean volts, mean amps, hottest plate)."""
    why = problem(False)
    if why:
        return why, 0, 0, plate_temp()
    sv = si = n = 0
    hot = 0
    player_.start(tab, seconds)
    try:
        while player_.busy():
            why = problem(True)
            if why:
                break
            sv += battery_volts()
            si += battery_amps()
            hot = max(hot, plate_temp())
            n += 1
            time.sleep_ms(5)
    finally:
        player_.stop()
    n = max(n, 1)
    return why or "ok", sv/n, si/n, hot


def tune(chain, volts_rms, freq=None, seconds=2):
    """From the USB prompt: drive one chain gently, to measure it with an oscilloscope.
    Example: tune('A', 1.0)"""
    if volts_rms > 3 or seconds > 5:
        raise ValueError("tuning is limited to 3 V and 5 seconds")
    if freq:
        cfg.F_HZ = freq
    v = [0j, 0j, 0j]
    v["ABC".index(chain)] = complex(volts_rms)
    tab = waves.table(v, cfg.VBAT_NOMINAL)
    why = problem(False)
    if why:
        print("not started:", why)
        return
    p = Player()
    p.start(tab, seconds)
    try:
        while p.busy() and not problem(True):
            time.sleep_ms(5)
    finally:
        p.close()


def exists(name):
    try:
        os.stat(name)
        return True
    except OSError:
        return False


def wait(seconds, blink_ms):
    end = time.ticks_add(time.ticks_ms(), int(seconds*1000))
    while time.ticks_diff(end, time.ticks_ms()) > 0:
        if arm.value():
            return False
        led.toggle()
        time.sleep_ms(blink_ms)
    led.value(0)
    return True


def session():
    if exists(KEY) or exists(LOG):
        print("Old results found. Copy off", KEY, SEAL, "and", LOG, "then delete them.")
        return
    print("Working out the waves...")
    tabs = {}
    for mode in waves.MODES:
        tabs[mode] = waves.table(waves.voltages(mode, cfg.AMPS*cfg.START_FRACTION, cfg.Z), cfg.VBAT_NOMINAL)
    order = plan.shuffled(cfg.RUNS_EACH, os.urandom)
    salt = "".join("%02x" % b for b in os.urandom(8))
    with open(KEY, "w") as f:
        f.write(salt+"\n"+"\n".join(order)+"\n")
    with open(SEAL, "w") as f:
        f.write(plan.seal(order, salt)+"\n")
    print("Order sealed:", plan.seal(order, salt))
    print("Throw the arm switch, then walk away. The light goes solid at time zero.")
    while arm.value():
        time.sleep_ms(50)
    if not wait(cfg.ARM_DELAY_S, 250):
        print("Disarmed.")
        return
    p = Player()
    led.value(1)                         # time zero: start the scale logger now
    t0 = time.ticks_ms()
    with open(LOG, "w") as f:
        f.write("run,start_s,seconds,fraction,result,volts,amps,hottest_c\n")
    led_off = 3
    period = cfg.RUN_S+cfg.REST_S
    for k in range(len(order)):
        due = 60+k*period
        while time.ticks_diff(time.ticks_ms(), t0) < due*1000:
            if time.ticks_diff(time.ticks_ms(), t0) > led_off*1000:
                led.value(0)
            if arm.value():
                print("Disarmed at run", k+1)
                return
            time.sleep_ms(1)
        gc.collect()
        start = time.ticks_diff(time.ticks_ms(), t0)/1000
        why, v, i, hot = run(p, tabs[order[k]], cfg.RUN_S)
        with open(LOG, "a") as f:
            f.write("%d,%.3f,%d,%.3f,%s,%.2f,%.2f,%.1f\n" %
                    (k+1, start, cfg.RUN_S, cfg.START_FRACTION, why, v, i, hot))
        print("run", k+1, why)           # never prints which kind of run it was
        if why != "ok":
            print("Stopped. Find the cause before going on.")
            return
    print("All runs finished.")


if __name__ == "__main__":
    session()
