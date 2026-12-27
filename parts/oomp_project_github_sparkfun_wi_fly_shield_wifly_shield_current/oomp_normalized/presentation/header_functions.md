# WiFly Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

## U1 · Arduino radio interface

SPI clock and data accompany CS. RX and TX have no peers. Verify D7 and D8 separately.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3.3V | 3.3 | — |
| 5V | 5V | — |
| A0 | A0 | — |
| A1 | A1 | — |
| A2 | A2 | — |
| A3 | A3 | — |
| A4 | A4 | — |
| A5 | A5 | — |
| AREF | AREF | — |
| D10 | CS | U3.6 (A0-/CS) |
| D2 | D2 | — |
| D3 | D3 | — |
| D4 | D4 | — |
| D5 | D5 | — |
| D6 | D6 | — |
| D7 | D7 | R10.1, U3.11 (/IRQ) |
| D8 | D8 | — |
| D9 | D9 | — |
| GND@0 | GND | C1.1, C2.C (-), C3.2, C4.2, JP1.2, JP2.2, JP3.2, R2.1, R4.1, R5.1, R6.1, R7.1 and 16 more in the pin evidence |
| GND@1 | GND | C1.1, C2.C (-), C3.2, C4.2, JP1.2, JP2.2, JP3.2, R2.1, R4.1, R5.1, R6.1, R7.1 and 16 more in the pin evidence |
| GND@2 | GND | C1.1, C2.C (-), C3.2, C4.2, JP1.2, JP2.2, JP3.2, R2.1, R4.1, R5.1, R6.1, R7.1 and 16 more in the pin evidence |
| D12 | MISO | U3.8 (NC-SO) |
| D11 | MOSI | U3.7 (A1-SI) |
| RES | RES | S1.1 |
| RX | RX | — |
| D13 | SCLK | U3.9 (SCL-SCLK) |
| TX | TX | — |
| VIN | VIN | U4.1 (IN), U4.3 (EN) |
