# ATSAMD09 D14 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · SWD debug

Connect a debugger to clock and data · Exposes +5V, 3.3V, GND, PA16, PA17, PA22, PA23 and more · connects to IC1 ATSAMD09D14A-MU / SW1 KMR2

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +5V | C4.1, U1.1 (IN), U1.3 (EN) |
| 2 | 3.3V | C1.1, C2.1, D2.A, IC1.24 (VDD), R1.2, R4.1, R5.1, U1.5 (OUT) |
| 3 | GND | C1.2, C2.2, C4.2, IC1.23 (GND), IC1.THERM (GND), R2.1, R3.2, SW1.A (P), SW1.A' (P1), U1.2 (GND) |
| 12 | PA16 | IC1.13 (PA16/I0/SERCOM1.2) |
| 11 | PA17 | IC1.14 (PA17/I1/SERCOM1.3) |
| 10 | PA22 | IC1.15 (PA22/I2C/I6/SERCOM1.0), R4.2 |
| 9 | PA23 | IC1.16 (PA23/I2C/I7/SERCOM1.1), R5.2 |
| 8 | PA24 | IC1.21 (PA24/I4/SERCOM1.2) |
| 7 | PA25 | IC1.22 (PA25/I5/SERCOM1.3) |
| 5 | SWCLK | IC1.19 (PA30/I2/SECOM1.0+2/SWCLK), R1.1 |
| 4 | SWDIO | IC1.20 (PA31/I3/SERCOM1.1+3/SWDIO) |
| 6 | ~{RESET} | IC1.18 (PA28/~{RESET}), SW1.B (S), SW1.B' (S1) |

## JP3 · Digital I/O

Connect external digital inputs or outputs · Exposes PA02, PA03, PA04, PA05, PA06, PA07, PA08 and more · connects to IC1 ATSAMD09D14A-MU

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | PA02 | IC1.1 (PA02/I2/AIN0) |
| 2 | PA03 | IC1.2 (PA03/I3/VREFA/AIN1) |
| 3 | PA04 | IC1.3 (PA04/I4/VREFB/AIN2/SERCOM0.2+0) |
| 4 | PA05 | IC1.4 (PA05/I5/AIN3/SERCOM0.3+1) |
| 5 | PA06 | IC1.5 (PA06/I6/AIN4/SERCOM0.0+2) |
| 6 | PA07 | IC1.6 (PA07/I7/AIN5/SERCOM0.1+3) |
| 7 | PA08 | IC1.7 (PA08/I6/SERCOM1+0.2) |
| 8 | PA09 | IC1.8 (PA09/I7/SERCOM1+0.3) |
| 9 | PA10 | IC1.9 (PA10/I2/AI18/SERCOM0.2) |
| 10 | PA11 | IC1.10 (PA11/I3/AIN9/SERCOM0.3) |
| 11 | PA14 | IC1.11 (PA14/I2C/AIN6/SERCOM0.0) |
| 12 | PA15 | IC1.12 (PA15/I2C/I1/AIN7/SERCOM0.1) |
