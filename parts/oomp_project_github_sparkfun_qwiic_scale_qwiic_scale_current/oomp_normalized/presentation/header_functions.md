# Qwiic Scale · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · Scale control

SCL and SDA reach U1 and both Qwiic sockets with 3.3V and ground.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | J2.2, J4.2, JP3.2, R1.2, U1.15 (DVDD) |
| 1 | GND | C9.2, C10.2, C12.2, D1.C, J2.1, J4.1, J7.2, J7.6 (2), JP1.1, JP1.4, U1.7 (REFN), U1.8 (AVSS) and 1 more in the pin evidence |
| 4 | SCL | J2.4, J4.4, R2.1, U1.13 (SCLK) |
| 3 | SDA | J2.3, J4.3, R3.1, U1.14 (SDIO) |

## J5 · ADC alert

INT and VDDA reach U1 directly.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | INT | U1.12 (DRDY) |
| 1 | VDDA | C9.1, C12.1, J7.1, J7.5 (1), JP1.5, U1.1 (REFP), U1.16 (AVDD) |

## JP2 · Bridge B

B+ and B- reach U1 directly. J1 selects the C11 branch.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | B+ | C11.2, U1.5 (VIN2P) |
| 2 | B- | J1.2, U1.4 (VIN2N) |

## JP1 · Bridge A

A+ and A- share J7. VDDA and GND supply excitation.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | A+ | J7.4, J7.8 (4), R10.1 |
| 3 | A- | J7.3, J7.7 (3), R9.1 |
| 1 | GND | C9.2, C10.2, C12.2, D1.C, J2.1, J3.1, J4.1, J7.2, J7.6 (2), U1.7 (REFN), U1.8 (AVSS), U1.9 (DVSS) |
| 4 | GND | C9.2, C10.2, C12.2, D1.C, J2.1, J3.1, J4.1, J7.2, J7.6 (2), U1.7 (REFN), U1.8 (AVSS), U1.9 (DVSS) |
| 5 | VDDA | C9.1, C12.1, J5.1, J7.1, J7.5 (1), U1.1 (REFP), U1.16 (AVDD) |
