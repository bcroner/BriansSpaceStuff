# Results from model/step_a_circuit.py

15 A in every plate, 1.375 inch 6061 tube with 0.035 inch wall.

| wave | scale change, g | heat in tube, W | power into plates, W |
|---|---|---|---|
| up | +1.37 | 73 | 299 |
| down | -1.37 | 73 | 299 |
| standing | -0.00 | 67 | 293 |

- copper loss 19 W a plate, 6 C warmer after 10 s
- voltage across a plate: up to 61 V rms

| driver | plates | tuning capacitance per plate, microfarads | drive needed, V rms |
|---|---|---|---|
| A | 1, 4r, 7, 10r | 2.09 | +19.9 |
| B | 2, 5r, 8, 11r | 2.03 | +6.7 |
| C | 3, 6r, 9, 12r | 2.09 | -6.7 |

- r means wired in reverse. A minus sign means that driver takes power back from its plates.
- a full bridge on 25.6 V gives at most 23 V rms
- battery current about 13 A at 88 % driver efficiency
