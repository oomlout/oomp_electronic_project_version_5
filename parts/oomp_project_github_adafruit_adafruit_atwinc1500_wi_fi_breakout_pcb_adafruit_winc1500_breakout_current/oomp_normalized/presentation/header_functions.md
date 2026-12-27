# Adafruit WINC1500 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Wi-Fi interface

RXD, SCK, CS, MOSI, CFG, EN, WAKE and RST cross U1. TXD, MISO and IRQ reach U$1 directly.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +5V | C1.1, R2.1, R7.1, U2.1 (IN), U2.3 (EN) |
| 11 | CFG_5V | R2.2, U1.2 (A1) |
| 6 | CS_5V | R7.2, U1.5 (A4) |
| 7 | EN_5V | R3.2, U1.6 (A5) |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, R1.1, R3.1, U$1.J12 (GND), U$1.J28 (GND), U$1.J9 (GND), U$1.MTGND (GND), U1.10 (GND), U1.19 (/OE) and 1 more in the pin evidence |
| 4 | MISO | U$1.J17 (MISO) |
| 5 | MOSI_5V | U1.4 (A3) |
| 9 | RST_5V | R1.2, U1.7 (A6) |
| 12 | RXD_5V | U1.9 (A8) |
| 3 | SCK_5V | U1.8 (A7) |
| 13 | TXD | U$1.J14 (TXD) |
| 10 | WAKE_5V | U1.3 (A2) |
| 8 | ~{IRQ} | U$1.J13 (~{IRQ}) |
