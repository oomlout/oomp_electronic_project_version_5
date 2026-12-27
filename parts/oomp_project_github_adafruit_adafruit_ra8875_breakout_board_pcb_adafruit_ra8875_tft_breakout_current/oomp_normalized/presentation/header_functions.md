# Adafruit RA8875 TFT Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · TFT host

SCK and MOSI enter U5. IC2 drives MISO under SPI_CS_3V. X and Y pairs share J1 and U1. WAIT and INT reach U1.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 13 | +3V3 | C4.1, C5.1, C6.1, C7.1, C11.1, C19.1, C21.1, IC2.5 (VCC), J1.4 (MS), R12.2, U1.13 (VDDP), U1.2 (OSC_VDDP) and 12 more in the pin evidence |
| 12 | BACKLITE | D4.C |
| 8 | CS | U5.7 (3A) |
| 14 | GND | C1.2, C2.1, C3.1, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 46 more in the pin evidence |
| 5 | INT | U1.8 (INT#) |
| 10 | MISO | IC2.4 (O) |
| 9 | MOSI | U5.5 (2A) |
| 7 | RESET | R12.1, U5.9 (4A) |
| 11 | SCK | U5.3 (1A) |
| 15 | VIN | C16.1, FB2.2 (P$2), L1.P$1 (1), R11.2, U3.5 (VIN) |
| 6 | WAIT | U1.7 (WAIT#) |
| 1 | X+ | J1.37 (MS), U1.75 (XP) |
| 2 | X- | J1.39 (MS), U1.72 (XN) |
| 4 | Y+ | J1.38 (MS), U1.73 (YP) |
| 3 | Y- | J1.40 (MS), U1.74 (YN) |
