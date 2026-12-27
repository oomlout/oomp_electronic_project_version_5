# ADXL362 BOB · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · ADXL362 SPI

Pins 1–4 run to U1 CS, MISO, MOSI and SCLK at P$8, P$7, P$6 and P$4.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | Net-(U1-MISO) | U1.P$7 (MISO) |
| 3 | Net-(U1-MOSI) | U1.P$6 (MOSI) |
| 4 | Net-(U1-SCLK) | U1.P$4 (SCLK) |
| 1 | Net-(U1-~{CS}) | U1.P$8 (~{CS}) |

## JP2 · Interrupts and supply

Pins 1–4 carry 3.3V, GND, INT1 and INT2. Both interrupt pins lead directly to U1.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.2, U1.P$1 (VDDIO), U1.P$14 (VS) |
| 2 | GND | C1.1, U1.P$12 (GND), U1.P$13 (GND), U1.P$16 (GND) |
| 3 | Net-(U1-INT1) | U1.P$11 (INT1) |
| 4 | Net-(U1-INT2) | U1.P$9 (INT2) |
