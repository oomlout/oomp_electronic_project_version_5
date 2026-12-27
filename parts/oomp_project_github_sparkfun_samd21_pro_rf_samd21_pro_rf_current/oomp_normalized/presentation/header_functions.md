# SAMD21 Pro RF · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J10 · SWD data

SWDIO connects to U4. The matching clock is on J14.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | SWDIO | TP1.P$1 (1), U4.46 (PA31(SWDIO/SER1:3+)) |

## J14 · SWD clock

SWDCLK connects to U4. The matching data contact is J10.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | SWDCLK | TP2.P$1 (1), U4.45 (PA30(SWCLK/SER1:2+)) |

## J4 · Radio feed

ANT reaches U3 and J13.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ANT | J13.FEED (SIGNAL), U3.ANT |

## J8 · USB rail

V_USB and ground reach J1 and U1.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.-, C2.1, C3.1, C4.1, C5.2, C6.1, C7.1, C9.2, C10.1, C11.1, C12.2, C13.- and 43 more in the pin evidence |
| 2 | V_USB | C9.1, C11.2, D3.A, D4.A, J1.VBUS, Q1.1 (G), R8.2, U1.4 (VIN) |

## J11 · SPI and analog

MISO, MOSI and SCK reach U4 with A0 to A4 and ground.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | A0 | U4.3 (A0_PA02(AIN0/DAC)) |
| 8 | A1 | U4.7 (A1_PB08(AIN2/SER4:0/TC4:0)) |
| 7 | A2 | U4.8 (A2_PB09(AIN3/SER4:1/TC4:1)) |
| 6 | A3 | U4.9 (A3_PA04(AIN4/REFB/SER0:0/TC0:0)) |
| 5 | A4 | U4.10 (A4_PA05(AIN5/SER0:1/TC0:1)) |
| 1 | GND | C1.-, C2.1, C3.1, C4.1, C5.2, C6.1, C7.1, C9.2, C10.1, C11.1, C12.2, C13.- and 43 more in the pin evidence |
| 2 | MISO | U3.MISO, U4.21 (PA12(I2C/SER2:0+)_MISO) |
| 3 | MOSI | U3.MOSI, U4.19 (PB10(SER4:2+)_MOSI) |
| 4 | SCK | U3.SCK, U4.20 (PB11(SER4:3+)_SCK) |

## J5 · Ground row

Every contact returns to ground.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.-, C2.1, C3.1, C4.1, C5.2, C6.1, C7.1, C9.2, C10.1, C11.1, C12.2, C13.- and 35 more in the pin evidence |
| 2 | GND | C1.-, C2.1, C3.1, C4.1, C5.2, C6.1, C7.1, C9.2, C10.1, C11.1, C12.2, C13.- and 35 more in the pin evidence |
| 3 | GND | C1.-, C2.1, C3.1, C4.1, C5.2, C6.1, C7.1, C9.2, C10.1, C11.1, C12.2, C13.- and 35 more in the pin evidence |
| 4 | GND | C1.-, C2.1, C3.1, C4.1, C5.2, C6.1, C7.1, C9.2, C10.1, C11.1, C12.2, C13.- and 35 more in the pin evidence |
| 5 | GND | C1.-, C2.1, C3.1, C4.1, C5.2, C6.1, C7.1, C9.2, C10.1, C11.1, C12.2, C13.- and 35 more in the pin evidence |
| 6 | GND | C1.-, C2.1, C3.1, C4.1, C5.2, C6.1, C7.1, C9.2, C10.1, C11.1, C12.2, C13.- and 35 more in the pin evidence |
| 7 | GND | C1.-, C2.1, C3.1, C4.1, C5.2, C6.1, C7.1, C9.2, C10.1, C11.1, C12.2, C13.- and 35 more in the pin evidence |
| 8 | GND | C1.-, C2.1, C3.1, C4.1, C5.2, C6.1, C7.1, C9.2, C10.1, C11.1, C12.2, C13.- and 35 more in the pin evidence |
| 9 | GND | C1.-, C2.1, C3.1, C4.1, C5.2, C6.1, C7.1, C9.2, C10.1, C11.1, C12.2, C13.- and 35 more in the pin evidence |

## J3 · Serial and I/O

RXI, TXO, reset, D2 to D5 and D9 with 3.3V and RAW.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C4.2, C6.2, C10.2, C12.1, C13.+, C14.2, D1.A, D6.A, J2.2, L1.1, LED0.1, R4.2 and 6 more in the pin evidence |
| 6 | D2 | U4.23 (PA14(XIN/SER2:2+)_D2) |
| 5 | D3 | U4.14 (PA09(I2C/AIN17/SER0:1+)_D3) |
| 4 | D4 | U4.13 (PA08(I2C/AIN16/SER0:0+)_D4) |
| 7 | D5 | U4.24 (PA15(XOUT/SER2:3+)_D5) |
| 3 | D9 | U4.12 (D9_PA07(AIN7/SER0:3/TC1:1)) |
| 1 | RAW | D3.C, F1.1, Q1.2 (S) |
| 10 | RXI | U4.16 (PA11(AIN19/SER0:3+)_D0/RX) |
| 9 | TXO | U4.15 (PA10(AIN18/SER0:2+)_D1/TX) |
| 8 | ~{RST} | R6.1, S3.1, U4.40 (~{RESET}) |

## J6 · Ground row

Every contact returns to ground.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.-, C2.1, C3.1, C4.1, C5.2, C6.1, C7.1, C9.2, C10.1, C11.1, C12.2, C13.- and 34 more in the pin evidence |
| 10 | GND | C1.-, C2.1, C3.1, C4.1, C5.2, C6.1, C7.1, C9.2, C10.1, C11.1, C12.2, C13.- and 34 more in the pin evidence |
| 2 | GND | C1.-, C2.1, C3.1, C4.1, C5.2, C6.1, C7.1, C9.2, C10.1, C11.1, C12.2, C13.- and 34 more in the pin evidence |
| 3 | GND | C1.-, C2.1, C3.1, C4.1, C5.2, C6.1, C7.1, C9.2, C10.1, C11.1, C12.2, C13.- and 34 more in the pin evidence |
| 4 | GND | C1.-, C2.1, C3.1, C4.1, C5.2, C6.1, C7.1, C9.2, C10.1, C11.1, C12.2, C13.- and 34 more in the pin evidence |
| 5 | GND | C1.-, C2.1, C3.1, C4.1, C5.2, C6.1, C7.1, C9.2, C10.1, C11.1, C12.2, C13.- and 34 more in the pin evidence |
| 6 | GND | C1.-, C2.1, C3.1, C4.1, C5.2, C6.1, C7.1, C9.2, C10.1, C11.1, C12.2, C13.- and 34 more in the pin evidence |
| 7 | GND | C1.-, C2.1, C3.1, C4.1, C5.2, C6.1, C7.1, C9.2, C10.1, C11.1, C12.2, C13.- and 34 more in the pin evidence |
| 8 | GND | C1.-, C2.1, C3.1, C4.1, C5.2, C6.1, C7.1, C9.2, C10.1, C11.1, C12.2, C13.- and 34 more in the pin evidence |
| 9 | GND | C1.-, C2.1, C3.1, C4.1, C5.2, C6.1, C7.1, C9.2, C10.1, C11.1, C12.2, C13.- and 34 more in the pin evidence |

## J9 · External on/off

VIN and the S1 output are exposed for an external switch.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | Net-(S1-O) | F1.2, S1.1 (O) |
| 1 | VIN | C5.1, S1.2 (P), U6.1 (IN), U6.3 (EN) |

## J7 · Battery rail

V_BATT and ground share J12 and the U1 charger.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.-, C2.1, C3.1, C4.1, C5.2, C6.1, C7.1, C9.2, C10.1, C11.1, C12.2, C13.- and 43 more in the pin evidence |
| 2 | V_BATT | C1.+, J12.2 (1), Q1.3 (D), R1.2, U1.3 (VBAT) |
