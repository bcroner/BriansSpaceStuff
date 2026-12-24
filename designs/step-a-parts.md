# Step A shopping list

For the aluminium tube step of the [open bench test](open-bench-test.md). Prices were seen online on 23 December 2026, before tax and shipping. Check each one before ordering.

**Total: about $1,300.** About $670 is listed prices and about $615 is estimates.

## Design changes from choosing real parts

| | Before | Now | Why |
|---|---|---|---|
| Drivers | 12 | 3 | Plates half a wave apart always fire together or exactly opposite, so four can share a driver |
| Current | 25 A | 15 A | Neighbouring plates pass power to each other, and at 25 A one driver would need about 33 V |
| Battery | 48 V | 24 V | Tuned coils need little voltage from the battery |
| Tube | 35 mm, 1 mm wall | 1.375 in, 0.035 in wall | Stock size |
| **Predicted scale change** | 2.5 g | **1.4 g** | Follows from the rows above |

## Listed prices

| Part | Quantity | Price | Source |
|---|---|---|---|
| Magnet wire, 26 AWG, 2.5 lb, 3,200 ft (26SNS2.5) | 1 | $58.12 | [eBay, Remington](https://www.ebay.com/itm/372053854673) |
| Film capacitor, 1 uF, 630 V DC, Panasonic ECW-FJ2J105Q1 | 30 (24 used) | $50.40 at $1.68 each | [Mouser](https://www.mouser.com/en/c/passive-components/capacitors/film-capacitors/?dielectric=Polypropylene+%28PP%29) |
| Raspberry Pi Pico 2 | 1 | $5.75 | [SparkFun](https://www.sparkfun.com/raspberry-pi-pico-2.html) |
| Battery, 24 V 10 Ah LiFePO4, Bioenno BLF-2410A | 1 | from $189.99 | [Bioenno](https://www.bioennopower.com/collections/24v-lifepo4-batteries) |
| Aluminium tube 6061, 1.375 in outside, 0.035 in wall, 24 in | 1 | $28.85 | [OnlineMetals](https://www.onlinemetals.com/buy/aluminum/1-375-od-x-0-035-wall-x-1-305-id-aluminum-round-tube-6061-t6-drawn/pid/14642?variant=14642_12_0) |
| Scale, 30 kg by 0.1 g, with RS232 (Joanlab) | 1 | $149.00 | [eBay](https://www.ebay.com/itm/235962135441) |
| Field meter, TriField TF2, 40 Hz to 100 kHz | 1 | $186.00 | [TriField](https://trifield.com/products/trifield%C2%AE-emf-meter-model-tf2) |

## Estimates, no price confirmed

| Part | Quantity | Guess |
|---|---|---|
| [Pololu G2 24v21 motor driver](https://core-electronics.com.au/pololu-g2-high-power-motor-driver-24v21.html), item 2995, used as a coil driver | 4 (1 spare) | $240 |
| Two-channel oscilloscope and current probe, for tuning. Borrow if possible | 1 | $150 |
| Emergency stop with pull cord, 25 A fuse, 14 AWG wire, connectors | 1 set | $60 |
| Clear acrylic or plywood for coil formers, frame and stand, nylon bolts | 1 set | $60 |
| Charger for the battery | 1 | $40 |
| Arm switch, light, 10k thermistor, 30 A current sensor with 3.3 V output, resistors | 1 set | $25 |
| Small film capacitors, 0.01 to 0.1 uF, for tuning | 1 set | $15 |
| Large 50 V capacitors across the drivers | 3 | $15 |
| Plastic tube of the same size, as the blank | 1 | $10 |

## Confirm before ordering

- **Battery:** it must give 20 A for 10 seconds. The calculation needs about 13 A. Ask the seller.
- **Scale:** ask for the RS232 version, since the listing calls it optional, and test it with a 0.5 g weight on arrival.
- **Drivers:** they are made for motors. Ask Pololu about driving a tuned coil at 20 kHz.
- **Capacitors:** each carries about 7.5 A. That is meant for 10 second bursts with rests, not continuous running.

## Winding the plates

1. Twist 12 strands of the 26 AWG wire together. Solid thick wire would overheat at 20 kHz.
2. Wind 20 turns flat between two discs, from 40 mm to 120 mm across, about 2 mm a turn. Each plate takes about 5 m of twisted wire plus leads.
3. Soak in insulating resin and let it cure.
4. Make 12. Measure each one: about 32 microhenries is expected.

The four-segment split for steering is left out here. This step only tests a straight push.

## Wiring

| Driver | Plates in series | Capacitance with each plate |
|---|---|---|
| A | 1, 4 reversed, 7, 10 reversed | about 2.1 uF |
| B | 2, 5 reversed, 8, 11 reversed | about 2.0 uF |
| C | 3, 6 reversed, 9, 12 reversed | about 2.1 uF |

Put the capacitors right beside each plate, so high voltage never builds up along the chain.

| Run | A | B | C |
|---|---|---|---|
| Wave up | leads | a sixth of a cycle later | a third of a cycle later |
| Wave down | a third later | a sixth later | leads |
| Standing | 18 A | off | 18 A, reversed |

Start with a bench supply limited to 1 A. Tune each chain with the tube in place, then raise the current in steps.

The controller code and pin connections are in [firmware](../firmware/README.md).

## Prediction for this version

| Run | Scale change |
|---|---|
| Wave up | 1.4 g more |
| Wave down | 1.4 g less |
| Standing wave, or plastic tube | none |

**Pass:** 1.0 to 1.8 g in the predicted directions, with the standing wave and plastic tube within 0.2 g.

## Safety

Each plate reaches about 61 V rms, or 86 V at the peaks, at 15 A. That is lower than the first design but can still injure or kill. Have someone experienced with power electronics build and check it. Remove rings and watches, keep people with pacemakers out of the room, and stand where the field meter reads below its 100 milligauss limit.

The numbers come from `model/step_a_circuit.py`, with output in [RESULTS_step-a-circuit.md](../RESULTS_step-a-circuit.md).
