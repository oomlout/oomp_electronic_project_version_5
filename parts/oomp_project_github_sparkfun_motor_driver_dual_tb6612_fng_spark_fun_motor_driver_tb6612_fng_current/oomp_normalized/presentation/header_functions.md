# SparkFun TB6612FNG v11 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Motor driver control

AIN1, AIN2, BIN1 and BIN2 set the bridge states. PWMA, PWMB and STBY control drive and standby.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header/motor_control`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | AIN1 | U1.21 (AIN1) |
| 2 | AIN2 | U1.22 (AIN2) |
| 5 | BIN1 | U1.17 (BIN1) |
| 6 | BIN2 | U1.16 (BIN2) |
| 8 | GND | C1.2, C2.2, C3.C (-), JP1.1, JP1.6, U1.10 (PGND2), U1.18 (GND), U1.3 (PGND1), U1.4 (PGND1), U1.9 (PGND2) |
| 1 | PWMA | U1.23 (PWMA) |
| 7 | PWMB | U1.15 (PWMB) |
| 4 | STBY | U1.19 (STBY) |

## JP1 · Dual motor outputs

U1 drives A01 and A02 for one winding and B01 and B02 for the other. VM and VCC are separate rails.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header/motor_outputs_power`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | A01 | U1.1 (A01), U1.2 (A01) |
| 4 | A02 | U1.5 (A02), U1.6 (A02) |
| 2 | B01 | U1.11 (B01), U1.12 (B01) |
| 3 | B02 | U1.7 (B02), U1.8 (B02) |
| 1 | GND | C1.2, C2.2, C3.C (-), JP2.8, U1.10 (PGND2), U1.18 (GND), U1.3 (PGND1), U1.4 (PGND1), U1.9 (PGND2) |
| 6 | GND | C1.2, C2.2, C3.C (-), JP2.8, U1.10 (PGND2), U1.18 (GND), U1.3 (PGND1), U1.4 (PGND1), U1.9 (PGND2) |
| 7 | VCC | C2.1, U1.20 (VCC) |
| 8 | VM | C1.1, C3.A (+), U1.13 (VM2), U1.14 (VM3), U1.24 (VM1) |
