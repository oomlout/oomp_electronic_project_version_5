# TPM Module 14 Pin LPC · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · LPC host

LAD0 to LAD3, LPC_CLK, LPC_FRAME, LPC_RESET and SERIRQ reach IC1. The host supplies VDD.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, IC1.16 (GND), IC1.26 (GND), IC1.32 (GND) |
| 14 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, IC1.16 (GND), IC1.26 (GND), IC1.32 (GND) |
| 5 | LAD0 | IC1.27 (LAD0) |
| 7 | LAD1 | IC1.24 (LAD1) |
| 9 | LAD2 | IC1.21 (LAD2) |
| 11 | LAD3 | IC1.19 (LAD3) |
| 1 | LPC_CLK | IC1.22 (LCLK) |
| 13 | LPC_FRAME | IC1.23 (LFRAME#), R1.2 |
| 3 | LPC_RESET | IC1.18 (LRESET#), R2.2 |
| 6 | SERIRQ | IC1.28 (SERIRQ) |
| 4 | VDD | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, IC1.1 (VDD), IC1.10 (VDD), IC1.20 (VDD), IC1.25 (VDD), IC1.9 (VDD), R1.1 and 1 more in the pin evidence |
| 2 | unconnected-(J1-Pin_2-Pad2) | — |
| 8 | unconnected-(J1-Pin_8-Pad8) | — |
| 10 | unconnected-(J1-Pin_10-Pad10) | — |
