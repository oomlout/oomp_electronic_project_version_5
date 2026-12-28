# Reset bias resistor

[MCU breakout](../board_pattern/README.md) / [Reset circuit](../functional_block/README.md) / Reset bias resistor

Proposed ID · `component_role_programming_reset_bias_resistor`

**Sets the resting level of the reset line.** When the pushbutton is open, the resistor provides a path to a supply rail. Pressing the switch drives the line in the other direction.

## Two ways to do the same job

| Connection | Name on the board page | What happens with the switch open |
|---|---|---|
| Reset to ground | Reset pull-down | The line is biased low. |
| Reset to supply | Reset pull-up | The line is biased high. |

Store the direction on the individual use. Keeping one shared role makes it possible to compare both circuits on one page.

## How to recognise it

1. Trace the reset net to the controller’s reset pin.
2. Check that the resistor connects the reset net directly to a known supply or ground.
3. Look at the switch, supervisor and other circuitry on the same net. Record uncertainty if the resistor could serve a different purpose.

A resistor in series with a switch needs its own interpretation. The value alone cannot identify its role.

## Real examples

| Board | Reference | Wiring | Proposed role |
|---|---|---|---|
| [CH552 QT Py](../../../../../parts/oomp_project_github_adafruit_adafruit_ch552_qt_py_pcb_adafruit_ch552_qt_py_current/README.md#programming-blocks) | R1 | R1.2 → IC1.7, R1.1 → GND | Reset pull-down |
| [QT Py CH32 V203](../../../../../parts/oomp_project_github_adafruit_adafruit_qt_py_ch32_v203_pcb_adafruit_qt_py_ch32_v203_current/README.md#programming-blocks) | R1 | R1.2 → IC2.4, R1.1 → 3.3 V | Reset pull-up |
| [CH552 QT Py](../../../../../parts/oomp_project_github_adafruit_adafruit_ch552_qt_py_pcb_adafruit_ch552_qt_py_current/README.md#programming-blocks) | R2 | R2.1 → boot button, R2.2 → D+ | Boot circuit, excluded from reset bias |

### Which physical part was used?

All three references match [10 kΩ, 0402 · electronic_resistor_0402_10000_ohm](https://oom.lt/electronic_resistor_0402_10000_ohm). This is the value observed in these designs. Its suitability for another controller depends on the circuit.

[Compare the full circuits](../functional_block/README.md) · [Proposed data records](../examples.yaml) · [Proposal overview](../README.md)