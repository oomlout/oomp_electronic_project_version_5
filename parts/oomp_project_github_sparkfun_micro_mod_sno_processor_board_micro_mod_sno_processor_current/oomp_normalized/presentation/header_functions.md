# Micro Mod Sno Processor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · FPGA programming

TCK, TMS, TDI and TDO reach U1 with 3.3V and ground.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, C3.1, C4.1, C5.1, C6.1, C9.1, C10.1, C11.1, C12.1, IC1.1 (VCCIO), IC1.10 (VCC), IC1.8 (3V3OUT) and 30 more in the pin evidence |
| 3 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.2, C9.2, C10.2, C11.2, C12.2, IC1.13 (GND), IC1.3 (GND) and 30 more in the pin evidence |
| 5 | GND | C2.2, C3.2, C4.2, C5.2, C6.2, C8.2, C9.2, C10.2, C11.2, C12.2, IC1.13 (GND), IC1.3 (GND) and 30 more in the pin evidence |
| 4 | TCK | R9.1, U1.G2 (TCK_DIFFIO_RX_L11P) |
| 8 | TDI | U1.F5 (TDI_DIFFIO_RX_L12N) |
| 6 | TDO | U1.F6 (TDO_DIFFIO_RX_L12P) |
| 2 | TMS | U1.G1 (TMS_DIFFIO_RX_L11N) |
| 9 | unconnected-(J2-GNDDTCT-Pad9) | — |
| 7 | unconnected-(J2-KEY-Pad7) | — |
| 10 | unconnected-(J2-~{RESET}-Pad10) | — |
