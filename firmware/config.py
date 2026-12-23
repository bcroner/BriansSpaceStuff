# Settings for the step A engine. Change these to match what you measure.

F_HZ = 20000            # wave frequency
AMPS = 15.0             # rms current in every plate for a full-power run
START_FRACTION = 0.2    # share of AMPS used until you raise it. Go up in small steps.

VBAT_NOMINAL = 25.6     # volts at the drivers under load
VBAT_MIN = 22.0         # stop below this
IBAT_MAX = 22.0         # stop above this, amps
TEMP_MAX = 60.0         # stop above this plate temperature, Celsius

RUN_S = 10              # length of a run
REST_S = 300            # rest between runs
RUNS_EACH = 10          # runs of each kind: up, down, standing
ARM_DELAY_S = 120       # time to walk away after the arm switch is thrown

# How the three plate chains act on each other: volts = Z x amps (ohms, complex).
# These start as calculated values. Replace them with your own measurements.
Z = (
    (0.419-1.867j, 0.029+2.362j, -0.015-1.336j),
    (0.029+2.362j, 0.417-2.341j, 0.029+2.362j),
    (-0.015-1.336j, 0.029+2.362j, 0.419-1.867j),
)

# Pins. GP0 to GP6 must stay in this order, because the wave engine writes them together.
# GP0 A.DIR  GP1 A.PWM  GP2 B.DIR  GP3 B.PWM  GP4 C.DIR  GP5 C.PWM  GP6 scope trigger
FIRST_PIN = 0
PIN_SLEEP = 8           # to SLP on all three drivers, with a 1k pull-down resistor
PIN_FAULT = (9, 10, 11) # from FLT on drivers A, B, C
PIN_ARM = 12            # arm switch to ground
PIN_LED = 13
ADC_VBAT, ADC_IBAT, ADC_TEMP = 26, 27, 28

VBAT_SCALE = 11.0       # divider: 100k over 10k
IBAT_ZERO_V = 1.65      # current sensor output at 0 A
IBAT_V_PER_A = 0.040    # current sensor slope
THERM_R0, THERM_BETA, THERM_PULLUP = 10000.0, 3950.0, 10000.0
