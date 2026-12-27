# Spark Fun Thing Plus ESP32 WROOM C · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J5 · Thing Plus I/O

TP_RX and TP_TX are separate from CH340. TP_SDA and TP_SCL reach J3. J2 shares SCK, POCI and PICO.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header/thing_plus`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 27 | 3.3V | C1.1, C2.1, C4.1, C5.1, C10.1, D5.VCC, J2.4 (VCC), JP1.2, R2.2, U2.2 (3V3), U3.5 (OUT), U7.16 (VCC) and 1 more in the pin evidence |
| 13 | ESP_4/TP_FB | U2.26 (IOA4) |
| 8 | ESP_12/GPIO1 | U2.14 (POCI2/IOA12) |
| 9 | ESP_13/GPIO0/LED | R4.1, U2.16 (PICO2/IOA13) |
| 3 | ESP_14/GPIO6 | U2.13 (SCK2/IOA14) |
| 5 | ESP_15/GPIO4 | U2.23 (CS2/IOA15) |
| 15 | ESP_16/TP_RX | U2.27 (IO16) |
| 14 | ESP_17/TP_TX | U2.28 (IO17) |
| 18 | ESP_18/TP_SCK | J2.5 (CLK/SCK), U2.30 (SCK3/IO18) |
| 16 | ESP_19/TP_POCI | J2.7 (DAT0/SDO), U2.31 (POCI3/IO19) |
| 1 | ESP_21/TP_SDA | J3.3, U2.33 (SDA/IO21), U4.8 (SDA) |
| 2 | ESP_22/TP_SCL | J3.4, U2.36 (SCL/IO22), U4.7 (SCL) |
| 17 | ESP_23/TP_PICO | J2.3 (CMD/SDI), U2.37 (PICO3/IO23) |
| 23 | ESP_25/TP_A1 | U2.10 (DAC1/IOA25) |
| 24 | ESP_26/TP_A0 | U2.11 (DAC2/IOA26) |
| 7 | ESP_27/GPIO2 | U2.12 (IOA27) |
| 4 | ESP_32/GPIO5 | U2.8 (XTAL_P/IOA32) |
| 6 | ESP_33/GPIO3 | U2.9 (XTAL_N/IOA33) |
| 22 | ESP_34/TP_A2 | U2.6 (IA34) |
| 19 | ESP_35/TP_A5 | U2.7 (IA35) |
| 20 | ESP_36/TP_A4 | U2.4 (SENSOR_VP/IA36) |
| 21 | ESP_39/TP_A3 | U2.5 (SENSOR_VN/IA39) |
| 25 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C10.2, C15.2, C19.2, D3.C, D5.GND and 41 more in the pin evidence |
| 11 | TP_EN | R8.2, U3.3 (EN) |
| 12 | V_BATT | C6.1, C15.1, J4.2 (+), Q3.3 (D), U1.3 (VBAT), U4.2 (CELL), U4.3 (VDD) |
| 10 | V_USB | C19.1, D4.A, J1.VBUS1 (VBUS), J1.VBUS2 (VBUS), JP2.2, Q3.1 (G), R7.2, U1.4 (VIN) |
| 26 | unconnected-(J5-AREF/NC-Pad26) | — |
| 28 | ~{RESET} | Q2.3 (C), R2.1, S4.3 (2), S4.4 (2), U2.3 (EN) |
