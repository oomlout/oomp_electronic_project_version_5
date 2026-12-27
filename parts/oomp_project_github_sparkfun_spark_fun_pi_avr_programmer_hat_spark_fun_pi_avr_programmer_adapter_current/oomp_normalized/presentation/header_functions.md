# Spark Fun Pi AVR Programmer ADAPTER · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · AVR target

Pins 2 to 4 carry MISO_C, MOSI_C and SCK_C. Pins 1, 5 and 6 take supply, ground and reset.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GND_C | J2.5 (CTS) |
| 2 | MISO_C | J2.2 (RXI) |
| 3 | MOSI_C | J2.1 (DTR) |
| 6 | RST_C | J2.4 (VCC) |
| 4 | SCK_C | J2.3 (TXO) |
| 1 | VCC_C | J2.6 (GND) |

## J2 · ISP cable

RXI, DTR and TXO carry MISO, MOSI and SCK. GND maps to supply and CTS to return.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GND_C | J1.5 |
| 2 | MISO_C | J1.2 |
| 1 | MOSI_C | J1.3 |
| 4 | RST_C | J1.6 |
| 3 | SCK_C | J1.4 |
| 6 | VCC_C | J1.1 |
