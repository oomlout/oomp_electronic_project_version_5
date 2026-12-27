# Adafruit DPI Kippah · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** U3 FAN5333BSX on FAN5331 device requires confirmation before relying on the backlight circuit.

## RPI1 · Pi host

R2 to R7, G2 to G7 and B2 to B7 share the display path with CLK, DE, HSYNC and VSYNC.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | J1.4 (MS), R5.2, TP8.TP |
| 17 | 3.3V | J1.4 (MS), R5.2, TP8.TP |
| 2 | 5.0V | C7.1, L1.P$1 (1), R1.2, TP7.TP, U3.5 (VIN) |
| 4 | 5.0V | C7.1, L1.P$1 (1), R1.2, TP7.TP, U3.5 (VIN) |
| 7 | B2 | R10.1 |
| 29 | B3 | R10.2 (1) |
| 31 | B4 | R10.3 (1) |
| 26 | B5 | R10.4 (1) |
| 24 | B6 | R11.1 |
| 21 | B7 | R11.2 (1) |
| 27 | CLK | R12.1 |
| 28 | DE | R12.4 (1) |
| 19 | G2 | R8.3 (1) |
| 23 | G3 | R8.4 (1) |
| 32 | G4 | R9.1 |
| 33 | G5 | R9.2 (1) |
| 8 | G6 | R9.3 (1) |
| 10 | G7 | R9.4 (1) |
| 14 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C7.2, C8.2, IC1.13 (SX-), IC1.20 (VSS), IC1.6 ((Y+)), IC1.8 (SY-), IC1.9 (SX+) and 20 more in the pin evidence |
| 20 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C7.2, C8.2, IC1.13 (SX-), IC1.20 (VSS), IC1.6 ((Y+)), IC1.8 (SY-), IC1.9 (SX+) and 20 more in the pin evidence |
| 25 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C7.2, C8.2, IC1.13 (SX-), IC1.20 (VSS), IC1.6 ((Y+)), IC1.8 (SY-), IC1.9 (SX+) and 20 more in the pin evidence |
| 30 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C7.2, C8.2, IC1.13 (SX-), IC1.20 (VSS), IC1.6 ((Y+)), IC1.8 (SY-), IC1.9 (SX+) and 20 more in the pin evidence |
| 34 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C7.2, C8.2, IC1.13 (SX-), IC1.20 (VSS), IC1.6 ((Y+)), IC1.8 (SY-), IC1.9 (SX+) and 20 more in the pin evidence |
| 39 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C7.2, C8.2, IC1.13 (SX-), IC1.20 (VSS), IC1.6 ((Y+)), IC1.8 (SY-), IC1.9 (SX+) and 20 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C7.2, C8.2, IC1.13 (SX-), IC1.20 (VSS), IC1.6 ((Y+)), IC1.8 (SY-), IC1.9 (SX+) and 20 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C7.2, C8.2, IC1.13 (SX-), IC1.20 (VSS), IC1.6 ((Y+)), IC1.8 (SY-), IC1.9 (SX+) and 20 more in the pin evidence |
| 15 | GPIO22 | TP2.TP |
| 16 | GPIO23 | TP3.TP |
| 18 | GPIO24 | TP4.TP |
| 22 | GPIO25 | TP12.TP |
| 37 | GPIO26 | TP13.TP |
| 13 | GPIO27 | TP1.TP |
| 5 | HSYNC | R12.2 (1) |
| 36 | R2 | R6.5 (2) |
| 11 | R3 | R6.6 (2) |
| 12 | R4 | R6.7 (2) |
| 35 | R5 | R6.8 (2) |
| 38 | R6 | R8.1 |
| 40 | R7 | R8.2 (1) |
| 3 | VSYNC | R12.3 (1) |
