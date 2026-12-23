# Open bench test: prove the plate drive

![Open test, steps A and B](../drawings/open-test.png)

This test uses the same 12 plates, firing order and power as the sealed test. Here the plates push on things already known to respond. It shows that the drive works, and it shows what a real push looks like on the scale.

It does **not** test the dark matter that passes through metal. Passing it does not show that the sealed engine will work.

## Predictions, made before building

| Step | Target | Wave up or forward | Wave reversed | Standing wave |
|---|---|---|---|---|
| A | Aluminium tube, engine on the scale | Scale reads 2.5 g more | 2.5 g less | No change |
| B | Salt water loop, 60 seconds | Dye drifts 61 mm | 61 mm the other way | No drift |

The plates are treated as rings of current: 20 turns, 25 A each, 20 kHz. The field on the centre line is about 13 millitesla.

## Step A: aluminium tube

The tube hangs from its own frame, through the holes in the plates, without touching the engine. The engine stands on the scale.

In the BDECAD model, the loose electrons in aluminium are bodies smaller than a hydrogen atom. The wave grips them, they pull the tube along, and the engine gets the equal and opposite push.

**To build it from parts on sale now, use the [shopping list](step-a-parts.md).** That version runs at 15 A with a slightly different tube, so its prediction is 1.4 g, not 2.5 g.

**Extra parts**

| Part | Quantity |
|---|---|
| Aluminium tube, 35 mm outside, 1 mm wall, 400 mm long | 1 |
| Plastic tube of the same size, as a blank | 1 |
| Wooden frame to hold the tube from above | 1 |
| Can lid and base with a 40 mm hole | 1 set |

**Steps**

1. Hang the tube with an even gap of about 2.5 mm all round. Slide paper round it to check it touches nothing.
2. Run for 10 seconds, then rest for five minutes. Do 10 runs each of wave up, wave down and standing wave, in shuffled order.
3. Repeat with the plastic tube. The scale should not move.
4. The tube warms by about 12 °C in each run. Let it cool.

**Pass**

- Wave up reads 1.7 to 3.2 g more, wave down 1.7 to 3.2 g less.
- Standing wave and plastic tube stay within 0.2 g.
- Battery power beyond coil and driver heat matches the heat in the tube, about 130 W.

## Step B: salt water loop

This shows the wave moving charged particles that are free to flow. A clear tube filled with strong salt water makes a flat loop, and one side runs through the plates. The engine lies on its side for this step.

**Extra parts**

| Part | Quantity |
|---|---|
| Clear tube, 34 mm bore, 38 mm outside, in a level loop 1.3 m round, with a joint so it can be threaded through the plates | 1 |
| Water with as much table salt as will dissolve | 1.5 litres |
| Food dye and a fine syringe through a rubber port | 1 |
| Ruler and a camera on a tripod | 1 |
| Drip tray, and a fan to cool the plates | 1 |

**Steps**

1. Level the loop, remove every bubble and wait an hour for the water to settle.
2. Add a drop of dye on the side away from the plates.
3. Film a 60 second run. The water takes about half a minute to get going.
4. Do 5 runs each of forward, reversed and standing, in shuffled order. Let the plates cool between runs, since each one warms them by about 27 °C.

**Pass:** average drift of 30 to 90 mm with the wave, reversing when the wave reverses, and under 10 mm for the standing wave. Heat can also stir water, but heat does not know which way the wave is running.

## Step C: glowing gas, later

Glowing gas is closest to what the engine would meet in space, but its push is tiny.

| Free electrons per cubic metre | Predicted push |
|---|---|
| 10,000,000,000,000,000 (weak glow) | 0.7 micronewtons |
| 100,000,000,000,000,000 | 7 micronewtons |
| 1,000,000,000,000,000,000 (bright, strongly powered) | 71 micronewtons |

These are upper estimates, since the magnetic field makes gas conduct less well. A lab scale cannot see any of them. This step belongs on the stage 2 wire balance.

## What the result means

| Result | Next step |
|---|---|
| A and B pass | The plate drive works. Go on to the [sealed test](engine-bench-test.md) with the same plates and scale |
| A fails | Fix the firing order, wiring or scale. A sealed test now would mean nothing |
| A passes, B fails | Check for bubbles, tilt and weak salt water |
| Open test passes, sealed test reads zero | The drive works, but nothing that passes through metal is being pushed |

## Cost

Allow about $300 to $600 beyond the stage 1 engine. That is a rough guess with no quotes taken.

## Safety

- The plates carry about 104 V at high current, enough to kill. **Salt water conducts, so a leak onto live plates could be deadly.** Coat the plates in insulating resin, put the tray under the loop, fit a ground-fault cutoff, and drain the loop before touching anything.
- The can is open in this test, so the field outside is stronger. Stand at least 1 m away and measure it. Nobody with a pacemaker or implant should be in the room.
- Take off rings and watches. Metal near the plates heats fast.
- Have someone experienced with high-voltage electronics build and check it.

The numbers come from `model/open_test.py`, with output in [RESULTS_open-test.md](../RESULTS_open-test.md).
