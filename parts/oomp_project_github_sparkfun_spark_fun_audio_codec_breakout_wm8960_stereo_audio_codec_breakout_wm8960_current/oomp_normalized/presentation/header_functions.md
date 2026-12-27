# Stereo Audio Codec Breakout WM8960 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · Digital audio

ADCDAT, DACDAT, frame and bit clocks reach U4 through R13 to R17. SCL and SDA share J1. EN reaches U3.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | 3.3V | C3.2, C4.2, C5.2, C13.1, I2C0.2, J1.2, LED0.2, SPKVDD0.1, U4.10 (DBVDD), U4.8 (DCVDD), Y1.1 (EN), Y1.4 (VCC) |
| 11 | ADCDAT | R16.1 |
| 12 | ADCLRC | R13.1 |
| 15 | BCLK | R15.1 |
| 13 | DACDAT | R17.1 |
| 14 | DACLRC | R14.1 |
| 3 | EN | R18.2, U3.3 (EN) |
| 1 | GND | C1.2, C3.1, C4.1, C5.1, C6.2, C7.2, C8.1, C9.1, C10.1, C12.2, C13.2, C14.2 and 21 more in the pin evidence |
| 16 | GND | C1.2, C3.1, C4.1, C5.1, C6.2, C7.2, C8.1, C9.1, C10.1, C12.2, C13.2, C14.2 and 21 more in the pin evidence |
| 2 | GND | C1.2, C3.1, C4.1, C5.1, C6.2, C7.2, C8.1, C9.1, C10.1, C12.2, C13.2, C14.2 and 21 more in the pin evidence |
| 6 | GND | C1.2, C3.1, C4.1, C5.1, C6.2, C7.2, C8.1, C9.1, C10.1, C12.2, C13.2, C14.2 and 21 more in the pin evidence |
| 7 | GND | C1.2, C3.1, C4.1, C5.1, C6.2, C7.2, C8.1, C9.1, C10.1, C12.2, C13.2, C14.2 and 21 more in the pin evidence |
| 10 | SCL | J1.4, R2.1, U4.17 (SCL) |
| 9 | SDA | J1.3, R3.1, U4.18 (SDA) |
| 5 | SPKVDD | C6.1, C7.1, SPKVDD0.2, U4.21 (SPKVDD2), U4.26 (SPKVDD1) |
| 4 | VIN | C1.1, C31.1, R18.1, SPKVDD0.3, U3.1 (IN) |

## J5 · Analog audio

Six AC-coupled inputs, MICBIAS, OUT3, HP_L and HP_R. The four speaker legs have shunt capacitors.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | AVDD | AVDD-ISO0.2, C10.2, U4.32 (AVDD) |
| 16 | GND | C1.2, C3.1, C4.1, C5.1, C6.2, C7.2, C8.1, C9.1, C10.1, C12.2, C13.2, C14.2 and 25 more in the pin evidence |
| 8 | HP_L | U4.31 (HEADPHONE_L) |
| 6 | HP_R | U4.29 (HEADPHONE_R) |
| 12 | LINPUT1 | R4.1 |
| 11 | LINPUT2 | R6.1 |
| 10 | LINPUT3 | R1.1 |
| 9 | MICBIAS | C9.2, U4.1 (MICBIAS) |
| 7 | OUT3 | U4.30 (OUT3) |
| 13 | RINPUT1 | R7.1 |
| 14 | RINPUT2 | R8.1 |
| 15 | RINPUT3 | R9.1 |
| 3 | SPK_LN | C15.1, L1.2 |
| 4 | SPK_LP | C16.1, L2.2 |
| 1 | SPK_RN | C18.1, L4.2 |
| 2 | SPK_RP | C17.1, L3.2 |
