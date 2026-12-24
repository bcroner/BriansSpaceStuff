#!/usr/bin/env python3
"""Records the scale on a computer. Needs: pip install pyserial

    python3 tools/log_scale.py /dev/tty.usbserial-1234 scale.csv --baud 9600

Press Enter the moment the engine's light goes solid. That sets time zero for both logs.
Press Ctrl-C to finish.
"""
import argparse
import re
import time

NUMBER = re.compile(r"([-+]?)\s*(\d+(?:\.\d+)?)")
UNITS = {"kg": 1000.0, "g": 1.0}


def grams(line):
    """Reads '+  12345.6 g' or 'ST,GS,+ 12.3456kg'. Returns grams, or None."""
    m = NUMBER.search(line)
    if not m:
        return None
    unit = re.search(r"(kg|g)\b", line[m.end():].lower())
    return (-1 if m[1] == "-" else 1)*float(m[2])*UNITS[unit[1] if unit else "g"]


def main():
    import serial
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("port")
    ap.add_argument("out")
    ap.add_argument("--baud", type=int, default=9600)
    a = ap.parse_args()
    with serial.Serial(a.port, a.baud, timeout=1) as s, open(a.out, "x") as f:
        for _ in range(3):
            print("scale says:", repr(s.readline().decode("ascii", "replace")))
        input("Press Enter when the engine's light goes solid... ")
        t0 = time.monotonic()
        s.reset_input_buffer()
        f.write("t_s,grams\n")
        n = 0
        try:
            while True:
                g = grams(s.readline().decode("ascii", "replace"))
                if g is not None:
                    f.write("%.3f,%.4f\n" % (time.monotonic()-t0, g))
                    f.flush()
                    n += 1
        except KeyboardInterrupt:
            print("\nsaved", n, "readings to", a.out)


if __name__ == "__main__":
    main()
