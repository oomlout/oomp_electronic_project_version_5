<!-- atlas-category:start -->
# Programming and debug

[Atlas](../../navigation/atlas/README.md) / [Interface](../interface/README.md) / [Programming and debug](README.md)

Connections for loading firmware and inspecting a target processor.

**252 distinct boards** · interface_programming · [Data](working.yaml) · [AI notes](README_AI.md)

| Group | Boards | What to compare |
|---|---:|---|
| [SWD](../interface_programming_swd/README.md) | 157 | A debug clock and bidirectional data line connect to the target. |
| [JTAG](../interface_programming_jtag/README.md) | 15 | Test clock and mode select control the serial test chain. Check the data paths as well. |
| [In-system programming](../interface_programming_isp/README.md) | 42 | A programming header exposes the processor programming signals without removing the device. |
| [UPDI](../interface_programming_updi/README.md) | 55 | A single programming data line reaches a compatible target. Verify its reference and return pins. |

One board can appear in several groups.

[![Programming and debug](summary.svg)](summary.svg)
<!-- atlas-category:end -->
