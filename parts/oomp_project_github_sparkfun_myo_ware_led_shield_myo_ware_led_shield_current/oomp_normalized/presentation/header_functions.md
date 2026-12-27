# Myo Ware LED Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Sensor supply

+VS and ground reach the +VS bypass branch.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +VS | C2.1, JP2.1, U1.3 (VBAT) |
| 2 | GND | C1.2, C2.2, D2.C, JP1.3, JP2.2, JP4.GND, R2.1, R4.1, U1.2 (VSS), U2.2 (V-), U2.4 (RLO) |

## JP1 · Muscle sensor

JP1 exposes RAW and SHLD_PWR. JP2 carries SIG and +VS. Both include return.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.2, D2.C, JP2.2, JP3.2, JP4.GND, R2.1, R4.1, U1.2 (VSS), U2.2 (V-), U2.4 (RLO) |
| 1 | RAW | — |
| 2 | SHLD_PWR | D3.6, D4.6, MODE0.2, U2.3 (V+) |

## JP2 · Muscle sensor

JP1 exposes RAW and SHLD_PWR. JP2 carries SIG and +VS. Both include return.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +VS | C2.1, JP3.1, U1.3 (VBAT) |
| 2 | GND | C1.2, C2.2, D2.C, JP1.3, JP3.2, JP4.GND, R2.1, R4.1, U1.2 (VSS), U2.2 (V-), U2.4 (RLO) |
| 3 | SIG | U2.5 (SIGIN) |
