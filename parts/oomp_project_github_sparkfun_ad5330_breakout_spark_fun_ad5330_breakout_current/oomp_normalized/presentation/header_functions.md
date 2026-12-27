# Spark Fun AD5330 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP8 · Power rails

Exposes GND, VCC

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.C (-), JP9.2, U1.5 (GND) |
| 2 | VCC | C1.1, C2.A (+), U1.12 (VDD), U1.3 (VREF) |

## JP9 · DAC output

VOUT comes from U1 VOUT on the AD5330. GND provides the reference.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.C (-), JP8.1, U1.5 (GND) |
| 1 | VOUT | U1.4 (VOUT) |

## JP7 · DAC write and mode

CS, WR, LDAC and CLR control loading. BUF, GAIN and PD set operating options.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | BUF | U1.1 (BUF) |
| 4 | CLR | U1.9 (CLR) |
| 1 | CS | U1.6 (CS) |
| 7 | GAIN | U1.8 (GAIN) |
| 3 | LDAC | U1.10 (LDAC) |
| 5 | PD | U1.11 (PD) |
| 2 | WR | U1.7 (WR) |

## JP6 · DAC data inputs

DB0 through DB7 carry the parallel conversion value to U1.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | DB0 | U1.13 (DB0) |
| 7 | DB1 | U1.14 (DB1) |
| 6 | DB2 | U1.15 (DB2) |
| 5 | DB3 | U1.16 (DB3) |
| 4 | DB4 | U1.17 (DB4) |
| 3 | DB5 | U1.18 (DB5) |
| 2 | DB6 | U1.19 (DB6) |
| 1 | DB7 | U1.20 (DB7) |
