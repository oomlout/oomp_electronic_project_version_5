# Adafruit FONA SIM5320 3 G Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Cellular control

TXD, RI and status use IC1. RXD uses D4. RTS uses Q2. The microphone and speaker pairs reach U1.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +5V | C1.1, CHRG0.A, U1.11 (USB_VBUS), U2.4 (VDD), X2.VBUS |
| 8 | CTS_5V | D3.C |
| 9 | DTR_5V | D6.C |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C14.5 (2), C14.8 (2), C15.4 (1) and 53 more in the pin evidence |
| 15 | MIC+ | C14.1, C14.2 (1), C15.1, C15.2 (1), U1.23 (MIC1P), X4.1-GND (TIP) |
| 16 | MIC- | C14.3 (1), C14.4 (1), C14.6 (2), C14.7 (2), C15.3 (1), C15.5 (2), C15.6 (2), C15.7 (2), U1.24 (MIC1N) |
| 14 | NETSTAT_5V | IC1.6 (O), R5.2 |
| 11 | PWRKEY_5V | D5.C |
| 13 | PWRSTAT_5V | IC1.3 (O), R4.2 |
| 5 | RESET_5V | U1.4 (RESET) |
| 12 | RI_5V | IC1.11 (O) |
| 10 | RTS_5V | Q2.3 (D), R8.1 |
| 6 | RXD_5V | D4.C |
| 17 | SPEAKER+ | C16.1, C16.2 (1), C17.1, C17.2 (1), U1.21 (SPK_M) |
| 18 | SPEAKER- | C16.3 (1), C16.4 (1), C16.6 (2), C16.7 (2), C17.3 (1), C17.5 (2), C17.6 (2), C17.7 (2), U1.22 (SPK_P) |
| 7 | TXD_5V | IC1.8 (O) |
| 2 | VBAT | C2.1, C3.1, C5.1, C6.1, C7.1, CN2.2, D1.C, L2.2, U1.38 (VBAT_BB), U1.39 (VBAT_BB), U1.62 (VBAT_RF), U1.63 (VBAT_RF) and 1 more in the pin evidence |
| 4 | VCCIO | IC1.14 (VCC), R8.2 |

## JP2 · Modem bus

I2C_SCL and I2C_SDA reach U1 directly. Check pull-ups and logic levels externally.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | I2C_SCL | U1.55 (I2C_SCL) |
| 1 | I2C_SDA | U1.56 (I2C_SDA) |
