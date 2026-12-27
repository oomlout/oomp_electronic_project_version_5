# Adafruit Py Ruler · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Serial, reset and battery

RXD and TXD share pins with SCK and MOSI, D3/A3 and D4/A2. Reset, VBAT and ground complete this row.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | D3_A3_PA07_RXD_SCK | IC3.8 (PA07/I7/AIN7/SERCOM0.3/I2SD0) |
| 3 | D4_A2_PA06_TXD_MOSI | IC3.7 (PA06/EINT6/AIN6/SERCOM0.2) |
| 2 | GND | C1.2, C2.2, C3.2, C8.2, CN1.BASE@1 (GND), CN1.BASE@2 (GND), CN1.GND, CN1.SPRT@1 (GND), CN1.SPRT@2 (GND), CN1.SPRT@3 (GND), CN1.SPRT@4 (GND), IC3.10 (GND) and 13 more in the pin evidence |
| 1 | VBAT | D3.A |
| 5 | ~{RESET} | IC3.26 (/RESET), Q2.A (P), Q2.A' (P1) |

## JP4 · I2C and analog access

SDA and SCL share D0/A4 and D2/A1. D2 also carries MISO. D1/A0, 3.3V and VBUS complete this row.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, C8.1, IC3.30 (VDDIN), IC3.9 (VDDA), LED1.3 (VDD), R4.2, U1.5 (OUT) |
| 4 | D0_A4_PA08_SDA | IC3.11 (PA08/I2C/AIN16/SERCOM0+2.0/I2SD1) |
| 3 | D1_A0_PA02 | IC3.3 (PA02/EINT2/AIN0/Y0/VOUT) |
| 2 | D2_A1_PA09_SCL_MISO | IC3.12 (PA09/I2C/I9/AIN17/SERCOM0+2.1/I2SMC) |
| 5 | VBUS | CN1.VBUS, D2.A |
