# pmod qspi psram · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** missing schematic export

## J1 · SPI access

Access the synchronous serial bus · Exposes +3V3, /SD0, /SCK, /SD1, /~CS~, /SD2, /BUTTON_B and more · connects to U1 LY68L6400 / SW2 SW_Push

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | +3V3 | C1.1, J3.2, U1.8 |
| 12 | +3V3 | C1.1, J3.2, U1.8 |
| 1 | /SD0 | J2.6, U1.5 |
| 2 | /SCK | J2.5, U1.6 |
| 3 | /SD1 | J2.4, U1.2 |
| 4 | /~CS~ | J2.1, U1.1 |
| 5 | /SD2 | J2.2, U1.3 |
| 6 | /BUTTON_B | SW2.1 |
| 7 | /SD3 | J2.3, U1.7 |
| 8 | /BUTTON_A | SW1.1 |
| 9 | GND | C1.2, J3.1, SW1.2, SW2.2, U1.4 |
| 10 | GND | C1.2, J3.1, SW1.2, SW2.2, U1.4 |

## J2 · SPI access

Access the synchronous serial bus · Exposes /SD0, /SCK, /SD1, /~CS~, /SD2, /SD3 · connects to U1 LY68L6400

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | /SD0 | J1.1, U1.5 |
| 5 | /SCK | J1.2, U1.6 |
| 4 | /SD1 | J1.3, U1.2 |
| 1 | /~CS~ | J1.4, U1.1 |
| 2 | /SD2 | J1.5, U1.3 |
| 3 | /SD3 | J1.7, U1.7 |

## J3 · Power rails

Exposes +3V3, GND

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +3V3 | C1.1, J1.11, J1.12, U1.8 |
| 1 | GND | C1.2, J1.9, J1.10, SW1.2, SW2.2, U1.4 |
