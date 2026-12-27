# Spark Fun MPU 9250 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Auxiliary I²C and sync

AUX_CL and AUX_DA expose the IMU auxiliary clock and data alongside FSYNC.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | AUX_CL | U1.7 (AUX_CL) |
| 3 | AUX_DA | U1.21 (AUX_DA) |
| 2 | FSYNC | U1.11 (FSYNC) |

## J1 · Shared clock and data

Shared clock and data pins expose I²C and part of the SPI interface. Chip select and SDO are separate.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.2, C2.2, SJ2.1, U1.18 (GND), U1.20 (GND), U1.CENTER (GND) |
| 1 | SCL/SCLK | R2.1, U1.23 (SCL/SCLK) |
| 2 | SDA/SDI | R1.1, U1.24 (SDA/SDI) |
| 3 | VDD | C2.1, SJ1.1, U1.13 (VDD) |

## J3 · Control and status

Use the control or status pins · Exposes AD0/SDO, INT, VDDIO, ~{CS} · connects to U1 MPU-9250

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | AD0/SDO | SJ2.3 |
| 4 | INT | U1.12 (INT) |
| 1 | VDDIO | R1.2, R2.2, R3.2, SJ1.2, U1.1 (VDDIO), U1.8 (VDDIO) |
| 3 | ~{CS} | R3.1, U1.22 (~{CS}) |
