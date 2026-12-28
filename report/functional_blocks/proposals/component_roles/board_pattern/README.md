# MCU breakout

[All board patterns](../../../../../navigation/board_pattern/README.md) / [MCU breakout](../../../../../navigation/board_pattern/mcu_breakout/README.md) · `board_pattern_mcu_breakout`

A programmable controller with accessible pins that let you connect your own circuit. Look for a path from the controller’s I/O pins to contacts a user can reach.

## What qualifies?

| Capability | What to check | CH552 QT Py example |
|---|---|---|
| Required · programmable controller | Identify the MCU and its signal pins. | B5 contains IC1, a CH552. |
| Required · exposed I/O | Trace usable signals to an external header, pad or edge contact. | IC1.11 reaches JP1.1 on A0/P1.1. IC1.6 reaches JP3.2 on SCK/P1.7. |
| Variant · USB-C data | Follow both data signals from the connector to the controller. | X6 D+ reaches IC1.14. D− reaches IC1.15. |
| Supporting · [reset](../functional_block/README.md) | Check how the controller restarts and what keeps the line stable. | B2 has a pushbutton, resistor and capacitor. |
| Supporting · power | Identify the supply source and how the controller receives its rail. | B6 produces 3.3 V from the 5 V rail. |
| Supporting · indicator | Determine who controls the light. | IC1.8 drives LED1 on NEOPIX. |

A programmable controller on a fixed-purpose product is weak evidence for this pattern. The exposed, reusable I/O is the distinguishing feature. A reset button and an onboard regulator are useful ways to implement the design. The broad pattern can also be met without either of them.

## Compare two boards

| Board | Reset circuit | Boot circuit |
|---|---|---|
| [Adafruit CH552 QT Py](../../../../../parts/oomp_project_github_adafruit_adafruit_ch552_qt_py_pcb_adafruit_ch552_qt_py_current/README.md#inside-the-board) | B2 · resistor to ground | B3 · pushbutton through R2 to D+ |
| [Adafruit QT Py CH32 V203](../../../../../parts/oomp_project_github_adafruit_adafruit_qt_py_ch32_v203_pcb_adafruit_qt_py_ch32_v203_current/README.md#inside-the-board) | B3 · resistor to 3.3 V | B2 · pushbutton on BOOT0 |

**Follow the difference** → [How the two reset circuits work](../functional_block/README.md)

[Design notes for this proposal](../README.md) · [Existing pattern definitions](../../../../../config/functional_blocks/board_patterns.yaml)