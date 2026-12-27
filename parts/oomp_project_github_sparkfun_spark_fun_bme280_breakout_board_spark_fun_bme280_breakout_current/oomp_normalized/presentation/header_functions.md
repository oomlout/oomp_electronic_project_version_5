# Spark Fun BME280 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Shared clock and data

Shared clock and data pins expose I²C and part of the SPI interface. Chip select and SDO are separate.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C2.1, JP2.5, R4.2, SJ1.2, SJ2.2, U1.P$6 (VDDIO), U1.P$8 (VDD) |
| 1 | GND | C1.2, C2.2, JP2.6, SJ3.1, U1.P$1 (GND1), U1.P$7 (GND2) |
| 4 | SCK/SCL | JP2.4, R2.1, U1.P$4 (SCK/SCL) |
| 3 | SDI/SDA | JP2.2, R1.1, U1.P$3 (SDI/SDA) |

## JP2 · I²C access + SPI access

Exposes 3.3V, GND, SCK/SCL, SDI/SDA, SDO/ADR, ~{CS} · connects to U1 BME280 / R2 4.7K

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C1.1, C2.1, JP1.2, R4.2, SJ1.2, SJ2.2, U1.P$6 (VDDIO), U1.P$8 (VDD) |
| 6 | GND | C1.2, C2.2, JP1.1, SJ3.1, U1.P$1 (GND1), U1.P$7 (GND2) |
| 4 | SCK/SCL | JP1.4, R2.1, U1.P$4 (SCK/SCL) |
| 2 | SDI/SDA | JP1.3, R1.1, U1.P$3 (SDI/SDA) |
| 3 | SDO/ADR | SJ3.2, U1.P$5 (SDO/ADR) |
| 1 | ~{CS} | R3.1, U1.P$2 (~{CS}) |
