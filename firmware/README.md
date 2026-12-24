# Step A controller

MicroPython code for the Raspberry Pi Pico 2. It fires the 12 plates through 3 drivers, runs the whole test by itself and hides which run is which.

**It has been tested on a computer against pretend hardware, never on a real Pico or real coils.** Do the low-power steps below before trusting it.

| File | Job |
|---|---|
| `main.py` | Runs the test and the safety checks |
| `waves.py` | Works out the drive waveform |
| `plan.py` | Shuffles the runs and seals the order |
| `config.py` | Settings and pins. The only file you should need to edit |

## Wiring

| Pico pin | Goes to |
|---|---|
| GP0, GP2, GP4 | DIR on drivers A, B, C |
| GP1, GP3, GP5 | PWM on drivers A, B, C, each with a 10k pull-down resistor |
| GP6 | Oscilloscope trigger |
| GP7 | Nothing |
| GP8 | SLP on all three drivers, with a 1k pull-down resistor |
| GP9, GP10, GP11 | FLT on drivers A, B, C |
| GP12 | Arm switch, to ground |
| GP13 | Light, through a 330 ohm resistor |
| GP26 | Battery voltage through 100k over 10k |
| GP27 | 30 A battery current sensor with a 3.3 V output |
| GP28 | 10k thermistor on a plate, with 10k up to 3.3 V |

The emergency stop must cut the battery wire itself, with a pull cord long enough to reach from where you stand. It must not depend on this code.

## First power-up, in order

1. With **no battery on the drivers**, copy the four files to the Pico. It must run MicroPython.
2. Look at GP0 to GP5 on the oscilloscope using `tune` from the USB prompt (press Ctrl-C first, then `import main`). `tune` needs the arm switch thrown and the battery sensor reading above 22 V, so feed the voltage divider from a bench supply.
3. Connect the drivers to a bench supply at 24 V limited to 1 A. Run `main.tune('A', 1.0)` and check that current flows in chain A only. Repeat for B and C.
4. Trim the small capacitors until measured voltages and currents agree with `Z` in `config.py`, or put your measured values into `Z`. This matters: wrong values give uneven currents.
5. With the tube in place, set `START_FRACTION` to 0.2 and check all three currents and their timing with the current probe. Raise it in steps to 1.0.

## Running the test

1. On the computer: `python3 tools/log_scale.py PORT scale.csv`
2. Power up the Pico. It prints a seal for the hidden order. Write it down or commit it.
3. Throw the arm switch and walk away. The light blinks for two minutes.
4. When the light goes solid, press Enter on the computer.
5. The 30 runs take about two hours and 35 minutes. Opening the arm switch stops everything.
6. Copy `log.csv`, `key.txt` and `seal.txt` off the Pico, then run:

        python3 tools/analyse.py log.csv scale.csv key.txt seal.txt

Do the plastic tube the same way and add `--blank`.

Use full power (`START_FRACTION = 1.0`) for the real test. At 0.2 the push is about 0.05 g, too small for the scale.

## What stops a run

A driver fault, battery below 22 V, more than 22 A, a plate above 60 °C, a missing temperature sensor or the arm switch opening. The hardware also counts out exactly 10 seconds and always ends with the drivers off, even if the program crashes.

These checks do not replace the fuse, the emergency stop or someone who knows power electronics.

## Checking the code

    python3 tests/test_step_a.py
