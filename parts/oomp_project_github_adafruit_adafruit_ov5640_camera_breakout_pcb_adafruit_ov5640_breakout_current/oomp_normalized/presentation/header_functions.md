# Adafruit OV5640 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** PCB legend and project identify OV5640 but X1 uses CAMERA_OV2640 and OV2640FSL. Confirm module and connector pinout against the intended variant.

## JP1 · Camera subset

Even data lines 2 to 8, SDA, HSYNC, PWDN and EXT_XCLK. SCL is separate.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | DATA2 | JP2.16, X1.19 (DATA2) |
| 7 | DATA4 | JP2.14, X1.22 (DATA4) |
| 6 | DATA6 | JP2.12, X1.18 (DATA6) |
| 5 | DATA8 | JP2.10, X1.14 (DATA8) |
| 4 | EXT_XCLK | JP2.8, SJ1.1 |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 11 more in the pin evidence |
| 3 | HSYNC | JP2.6, X1.9 (HSYNC) |
| 9 | PWDN | JP2.18, R6.1, X1.8 (PWDN) |
| 2 | SDA | JP2.4, R4.2, X1.3 (SDA) |

## JP2 · Camera interface

DATA2 to DATA9, SDA/SCL, PCLK, both syncs, PWDN and reset reach X1. EXT_XCLK uses SJ1.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C2.1, C11.1, C12.1, OSC1.1 (INH), OSC1.4 (VCC), R1.1, R2.1, R4.1, R5.1, SJ2.2, U1.1 (IN) and 4 more in the pin evidence |
| 16 | DATA2 | JP1.8, X1.19 (DATA2) |
| 15 | DATA3 | X1.21 (DATA3) |
| 14 | DATA4 | JP1.7, X1.22 (DATA4) |
| 13 | DATA5 | X1.20 (DATA5) |
| 12 | DATA6 | JP1.6, X1.18 (DATA6) |
| 11 | DATA7 | X1.16 (DATA7) |
| 10 | DATA8 | JP1.5, X1.14 (DATA8) |
| 9 | DATA9 | X1.12 (DATA9) |
| 8 | EXT_XCLK | JP1.4, SJ1.1 |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 11 more in the pin evidence |
| 6 | HSYNC | JP1.3, X1.9 (HSYNC) |
| 7 | PCLK | C6.1, X1.17 (PCLK) |
| 18 | PWDN | JP1.9, R6.1, X1.8 (PWDN) |
| 3 | SCL | R2.2, X1.5 (SCL) |
| 4 | SDA | JP1.2, R4.2, X1.3 (SDA) |
| 5 | VSYNC | X1.7 (VSYNC) |
| 17 | ~{RESET} | C4.1, R5.2, X1.6 (~{RESET}) |
