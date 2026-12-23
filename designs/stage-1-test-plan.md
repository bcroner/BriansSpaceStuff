# Stage 1 test plan: rules fixed in advance

Written 23 December 2026, before any engine was built. If a rule changes, record the change and the reason here before the next run.

**Claim under test:** a travelling 20 kHz magnetic wave pushes on dark matter that passes through metal, and so pushes a fully sealed engine.

| | |
|---|---|
| Engine | 12 flat spiral plates in a sealed 3 mm aluminium can |
| Power | 1 kW from the internal battery for 10 seconds |
| Runs, upright | 20 wave up, 20 wave down, 20 standing wave |
| Runs, on its side | 20 wave forward, 20 wave back, 20 standing wave |
| Order | Shuffled by computer. Nobody sees which run is which until all are done |
| Rest between runs | 5 minutes |
| Reading | Average of the last 5 seconds of the run, minus the average of the 10 seconds before it |

**Predicted direction:** the engine moves opposite to the wave. Wave up pushes the engine down, so the scale reads more. A shift the other way does not pass.

**Pass, all four needed**

1. Wave up **raises** the average reading by at least 0.5 g compared with the standing wave.
2. Wave down **lowers** it by at least 0.5 g.
3. Each shift is at least five times its own uncertainty.
4. Runs on the side shift the reading by less than 0.1 g.

**Also reported, whatever it shows:** power drawn in travelling and standing runs. A push of 0.1 N needs about 400 W extra. A shift without the matching power counts as an error to find, not a pass.

**A run may be thrown out only if** the battery cuts off, the scale loses its data link, or the reading drifts more than 0.2 g in the 10 seconds before it. This is decided before the shuffle is revealed.

**Fail:** anything else. The result is then "this engine pushes less than 0.005 N per kW", and BSS-V and BSS-VA are marked as not supported.

**Changes to this plan**

- 23 December 2026, before any engine was built: the pass rule now names a direction, because the model predicts one. Either direction passed before.

**Every result gets published here,** pass or fail, with the raw data.
