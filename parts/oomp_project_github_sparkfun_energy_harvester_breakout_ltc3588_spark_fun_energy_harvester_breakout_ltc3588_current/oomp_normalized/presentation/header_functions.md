# Spark Fun Energy Harvester Breakout LTC3588 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Harvester settings and status

D0 and D1 reach U1 selection pins. The net named EN reaches U1 PGOOD.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | D0 | SJ2.2, U1.9 (D0) |
| 3 | D1 | SJ1.2, U1.8 (D1) |
| 2 | EN | U1.10 (PGOOD) |
| 5 | GND | C1.2, C7.C (-), JP4.4, JP4.5, SJ1.1, SJ2.1, U1.GND |
| 1 | VCC | C7.A (+), U1.6 (VOUT), U2.2 |

## JP4 · Energy harvester inputs

PZ1 and PZ2 reach the LTC3588 piezo inputs. VIN and GND expose the input rail.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.2, C7.C (-), JP2.5, SJ1.1, SJ2.1, U1.GND |
| 5 | GND | C1.2, C7.C (-), JP2.5, SJ1.1, SJ2.1, U1.GND |
| 3 | PZ1 | U1.1 (PZ1) |
| 2 | PZ2 | U1.2 (PZ2) |
| 1 | VIN | C3.1, U1.4 (VIN) |
