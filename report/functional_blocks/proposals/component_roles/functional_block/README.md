# Reset circuit

[Functional blocks](../../../../../navigation/functional_block/README.md) / [Programming](../../../../../navigation/functional_block/programming/README.md) / [Reset](../../../../../navigation/functional_block/programming/reset/README.md)

`functional_block_programming_reset` · Used in [MCU breakouts](../board_pattern/README.md)

A reset circuit lets a controller restart. In these two designs, a resistor sets the resting level of the reset line. Pressing the button connects that line to the opposite rail.

## What’s inside?

| Role | What it does | When to expect it |
|---|---|---|
| Reset switch | Lets the user drive the reset line to a known level. | Manual reset designs |
| [Reset bias resistor](../component_role/README.md) | Pulls the line towards its resting voltage while the switch is open. | Designs using an external pull resistor |
| Capacitor on the reset line | Couples a change in voltage onto the reset node. | Present in the CH552 example. The intended timing needs separate evidence. |

The controller’s reset input is the destination. Check the controller pin before assuming that a switch is a reset switch. A boot button can look almost identical.

## Which way does the signal move?

| | [CH552 QT Py · B2](../../../../../parts/oomp_project_github_adafruit_adafruit_ch552_qt_py_pcb_adafruit_ch552_qt_py_current/README.md#programming-blocks) | [QT Py CH32 V203 · B3](../../../../../parts/oomp_project_github_adafruit_adafruit_qt_py_ch32_v203_pcb_adafruit_qt_py_ch32_v203_current/README.md#programming-blocks) |
|---|---|---|
| Controller input | IC1.7 | IC2.4 |
| Reset net as drawn | `~{RESET}` | `!RESET` |
| Switch open | R1 pulls towards ground | R1 pulls towards 3.3 V |
| Switch pressed | B1 connects to 3.3 V | B1 connects to ground |
| Capacitor | C4, 1 µF between reset and 3.3 V | None assigned to this block |
| Design | [adaf_5fe10d](../../../../../parts/functional_block_programming_reset/example/example_0042/README.md) | [adaf_6cb89c](../../../../../parts/functional_block_programming_reset/example/example_0044/README.md) |

Both designs use the same resistor. The wiring reverses its job. The table describes the external connections in CAD. The active level and reset timing need device-specific verification. The net name alone cannot establish either.

**Next** → [Why R1 is a reset bias resistor and R2 is not](../component_role/README.md)

### Checking the evidence

The source references below are local to each board. In the table, B1 is the button’s reference, while B2 and B3 in the headings identify functional blocks.

[CH552 analysis](../../../../../parts/oomp_project_github_adafruit_adafruit_ch552_qt_py_pcb_adafruit_ch552_qt_py_current/oomp_normalized/analysis/functional_blocks.yaml) · [CH32 analysis](../../../../../parts/oomp_project_github_adafruit_adafruit_qt_py_ch32_v203_pcb_adafruit_qt_py_ch32_v203_current/oomp_normalized/analysis/functional_blocks.yaml) · [Proposal overview](../README.md)