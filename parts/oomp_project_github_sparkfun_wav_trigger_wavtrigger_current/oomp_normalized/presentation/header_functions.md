# wavtrigger · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** U2 MIC5323-3.3 value overrides MIC5205 device. Confirm the regulator and BP pin.

## J5 · Speaker output

SPKR+ and SPKR- reach U6. Neither is the ground return.

[Highlight B85](functional_blocks.html#B85) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | SPKR+ | U6.8 (VO2) |
| 1 | SPKR- | R10.2, U6.5 (VO1) |

## J9 · VIN input

GND to U2. VIN to U1.

[Highlight B86](functional_blocks.html#B86) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C16.1 and 54 more in the pin evidence |
| 2 | VIN | C1.1, J1.VIN0 (PWR), U1.3 (IN) |

## J8 · Play status

+5V to U1. GND to U2. PLAYOUT to U4. VCC to U2.

[Highlight B87](functional_blocks.html#B87) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | +5V | C2.1, C3.1, C31.2, R49.1, SJ2.2, SJ3.1, SJ3.2, U1.2 (OUT), U1.4 (OUT), U2.1 (IN), U2.3 (EN), U6.6 (VDD) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C16.1 and 54 more in the pin evidence |
| 2 | PLAYOUT | U4.25 (PC5) |
| 3 | VCC | C5.1, C9.1, C10.1, C11.1, C12.1, C13.1, C15.1, C18.1, C19.1, C21.2, C22.1, C26.2 and 37 more in the pin evidence |

## J4 · Serial link

TXD is direct. R15 links pin 4 to RXD. SJ2 can join pin 3 and +5V.

[Highlight B88](functional_blocks.html#B88) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C16.1 and 54 more in the pin evidence |
| 3 | Net-(J4-Pad3) | SJ2.1 |
| 4 | Net-(J4-Pad4) | R15.2 |
| 5 | TXD | U4.42 (PA9/UART1_TX) |
| 2 | unconnected-(J4-Pad2) | — |
| 6 | unconnected-(J4-Pad6) | — |

## J6 · Trigger inputs

TRIG08 through TRIG15 each use 100 ohms. VCC bias resistors are DNP.

[Highlight B89](functional_blocks.html#B89) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C16.1 and 47 more in the pin evidence |
| 11 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C16.1 and 47 more in the pin evidence |
| 13 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C16.1 and 47 more in the pin evidence |
| 15 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C16.1 and 47 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C16.1 and 47 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C16.1 and 47 more in the pin evidence |
| 7 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C16.1 and 47 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C16.1 and 47 more in the pin evidence |
| 2 | Net-(J6-Pad2) | R11.1, R32.1 |
| 4 | Net-(J6-Pad4) | R12.1, R31.1 |
| 6 | Net-(J6-Pad6) | R13.1, R30.1 |
| 8 | Net-(J6-Pad8) | R18.1, R29.1 |
| 10 | Net-(J6-Pad10) | R21.1, R28.1 |
| 12 | Net-(J6-Pad12) | R22.1, R27.1 |
| 14 | Net-(J6-Pad14) | R23.1, R26.1 |
| 16 | Net-(J6-Pad16) | R24.1, R25.1 |

## J7 · Trigger inputs

TRIG00 through TRIG07 each use 100 ohms. VCC bias resistors are DNP.

[Highlight B90](functional_blocks.html#B90) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C16.1 and 47 more in the pin evidence |
| 11 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C16.1 and 47 more in the pin evidence |
| 13 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C16.1 and 47 more in the pin evidence |
| 15 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C16.1 and 47 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C16.1 and 47 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C16.1 and 47 more in the pin evidence |
| 7 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C16.1 and 47 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C16.1 and 47 more in the pin evidence |
| 2 | Net-(J7-Pad2) | R40.1, R48.1 |
| 4 | Net-(J7-Pad4) | R39.1, R47.1 |
| 6 | Net-(J7-Pad6) | R38.1, R46.1 |
| 8 | Net-(J7-Pad8) | R37.1, R45.1 |
| 10 | Net-(J7-Pad10) | R36.1, R44.1 |
| 12 | Net-(J7-Pad12) | R35.1, R43.1 |
| 14 | Net-(J7-Pad14) | R34.1, R42.1 |
| 16 | Net-(J7-Pad16) | R33.1, R41.1 |
