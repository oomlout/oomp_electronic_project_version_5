# SparkFun Fingerprint Sensor - FPC2534 (Qwiic) · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** FPC2534 title and FPC2354 value disagree

## J3 · I²C clock contact

SCL is available separately from SDA on J6.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | SCL | J1.4 (Pin_4), J2.4 (Pin_4), R12.1, U1.B5 (SCL) |

## J6 · I²C data contact

SDA is available separately from SCL on J3.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | SDA | J1.3 (Pin_3), J2.3 (Pin_3), R11.1, U1.B4 (SDA) |

## J5 · Fingerprint sensor SPI

SCK, PICO, POCI and CS carry the SPI interface alongside reset and enable.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | EN | R9.1, U2.3 (EN) |
| 6 | PICO | U1.F2 (PICO) |
| 5 | POCI | U1.D2 (POCI) |
| 4 | SCK | U1.E2 (SCK) |
| 3 | ~{CS} | U1.C2 (~{CS}) |
| 1 | ~{RST} | R1.1, U1.B6 (~{RST}) |

## J7 · UART serial

Connect serial transmit and receive lines · Exposes 3.3V, GND, GPIO1, IRQ, RX, TX · connects to U1 FPC2354

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C4.1, C5.1, J1.2 (Pin_2), J2.2 (Pin_2), JP1.2 (B), JP4.2 (B), R1.2, R5.2, R8.2, U1.A2 (3V3), U1.A7 (3V3), U1.H2 (3V3) and 2 more in the pin evidence |
| 6 | GND | C2.2, C3.2, C4.2, C5.2, D1.1 (K), D2.1 (K), J1.1 (Pin_1), J2.1 (Pin_1), J4.GND, J4.S (SHIELD), JP5.2 (B), R2.1 and 8 more in the pin evidence |
| 5 | GPIO1 | R10.2, U1.B7 (GPIO1) |
| 2 | IRQ | U1.E7 (IRQ) |
| 4 | RX | U1.G4 (RX) |
| 3 | TX | U1.G3 (TX) |
