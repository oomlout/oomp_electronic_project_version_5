# Adafruit Neo Trellis M4 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm IC1 drive family. The 74HCT1G125DBV value conflicts with the AHC device.

## JP1 · Edge expansion

The five SMT contacts share SCL, SDA, INT, VDD and GND with the other edge rows. Check the I2C level.

[Highlight B59](functional_blocks.html#B59) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 68 more in the pin evidence |
| 1 | INT | IC4.9 (PA04/I4/VREFB/AIN4/SERCOM0.0), JP2.1, JP3.1, JP4.1, R2.2 (1) |
| 4 | SCL | CONN1.4 (SCL), IC4.8 (PB09/I9/AIN3/SERCOM4.1), JP2.4, JP3.4, JP4.4, R2.4 (1) |
| 5 | SDA | CONN1.3 (SDA), IC4.7 (PB08/I8/AIN2/SERCOM4.0), JP2.5, JP3.5, JP4.5, R2.3 (1) |
| 2 | VDD | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.1, D34.C, IC1.5 (VCC), JP2.2, JP3.2, JP4.2 and 34 more in the pin evidence |

## JP2 · Edge expansion

The five SMT contacts share SCL, SDA, INT, VDD and GND with the other edge rows. Check the I2C level.

[Highlight B60](functional_blocks.html#B60) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 68 more in the pin evidence |
| 1 | INT | IC4.9 (PA04/I4/VREFB/AIN4/SERCOM0.0), JP1.1, JP3.1, JP4.1, R2.2 (1) |
| 4 | SCL | CONN1.4 (SCL), IC4.8 (PB09/I9/AIN3/SERCOM4.1), JP1.4, JP3.4, JP4.4, R2.4 (1) |
| 5 | SDA | CONN1.3 (SDA), IC4.7 (PB08/I8/AIN2/SERCOM4.0), JP1.5, JP3.5, JP4.5, R2.3 (1) |
| 2 | VDD | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.1, D34.C, IC1.5 (VCC), JP1.2, JP3.2, JP4.2 and 34 more in the pin evidence |

## JP3 · Edge expansion

The five SMT contacts share SCL, SDA, INT, VDD and GND with the other edge rows. Check the I2C level.

[Highlight B61](functional_blocks.html#B61) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 68 more in the pin evidence |
| 1 | INT | IC4.9 (PA04/I4/VREFB/AIN4/SERCOM0.0), JP1.1, JP2.1, JP4.1, R2.2 (1) |
| 4 | SCL | CONN1.4 (SCL), IC4.8 (PB09/I9/AIN3/SERCOM4.1), JP1.4, JP2.4, JP4.4, R2.4 (1) |
| 5 | SDA | CONN1.3 (SDA), IC4.7 (PB08/I8/AIN2/SERCOM4.0), JP1.5, JP2.5, JP4.5, R2.3 (1) |
| 2 | VDD | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.1, D34.C, IC1.5 (VCC), JP1.2, JP2.2, JP4.2 and 34 more in the pin evidence |

## JP4 · Edge expansion

The five SMT contacts share SCL, SDA, INT, VDD and GND with the other edge rows. Check the I2C level.

[Highlight B62](functional_blocks.html#B62) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 68 more in the pin evidence |
| 1 | INT | IC4.9 (PA04/I4/VREFB/AIN4/SERCOM0.0), JP1.1, JP2.1, JP3.1, R2.2 (1) |
| 4 | SCL | CONN1.4 (SCL), IC4.8 (PB09/I9/AIN3/SERCOM4.1), JP1.4, JP2.4, JP3.4, R2.4 (1) |
| 5 | SDA | CONN1.3 (SDA), IC4.7 (PB08/I8/AIN2/SERCOM4.0), JP1.5, JP2.5, JP3.5, R2.3 (1) |
| 2 | VDD | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C9.1, D34.C, IC1.5 (VCC), JP1.2, JP2.2, JP3.2 and 34 more in the pin evidence |

## X2 · SWD debug

SWDIO and SWCLK reach the controller. Check reset and target supply before attaching a probe.

[Highlight B63](functional_blocks.html#B63) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C10.1, C11.1, C12.1, C14.1, C23.1, CONN1.2 (V+), FB2.2 (P$2), FB3.1 (P$1), IC4.17 (VDDIO), IC4.36 (VDDIO), IC4.44 (VDDIO), L2.3 (VDD) and 13 more in the pin evidence |
| 3 | GND | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 67 more in the pin evidence |
| 5 | GND | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 67 more in the pin evidence |
| 4 | SWCLK | IC4.45 (PA30/I14/SECOM1.2/SWCLK), R11.1, TP5.P$1 |
| 2 | SWDIO | IC4.46 (PA31/I15/SECOM1.3/SWDIO), TP6.P$1 |
| 9 | unconnected-(X2-GNDDETECT-Pad9) | — |
| 7 | unconnected-(X2-KEY-Pad7) | — |
| 6 | unconnected-(X2-SWO-Pad6) | — |
| 8 | unconnected-(X2-TDI-Pad8) | — |
| 10 | ~{RESET} | C15.2, IC4.40 (/RESET), R2.1, SW1.1 (P), SW1.3 (P1), TP7.P$1 |
