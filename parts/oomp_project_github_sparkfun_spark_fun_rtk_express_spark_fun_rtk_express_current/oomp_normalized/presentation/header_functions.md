# Spark Fun RTK Express · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J17 · I2C expansion

ESP21/SDA and ESP22/SCL share the Qwiic pair with J4 and the internal connector.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, C7.2, C10.1, C11.1, C13.1, C14.1, C16.1, J1.4, J2.1, J4.2, J12.4, J13.2 and 22 more in the pin evidence |
| 3 | ESP_21/SDA | J4.3, J13.3, R2.P7 (2), U5.33 (SDA/IO21), U1.2 (Y2), U7.8 (SDA), U13.4 (SDA/SDI/SDO) |
| 4 | ESP_22/SCL | J4.4, J13.4, R2.P8 (2), U5.36 (SCL/IO22), U1.15 (X2), U7.7 (SCL), U13.1 (SCL/SPC) |
| 1 | GND | C1.2, C2.2, C7.1, C10.2, C11.2, C12.2, C13.2, C14.2, C16.2, C21.2, D2.2, D6.2 and 141 more in the pin evidence |

## J18 · Accelerometer IRQ

ESP_4/ACCEL_INT joins U13. Check the external interrupt load.

[Highlight B57](functional_blocks.html#B57) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ESP_4/ACCEL_INT | JP1.1, U13.12 (INT1) |

## J10 · Battery rail

V_BATT and GND join the fuel gauge path. Verify charging and the link to J8.

[Highlight B58](functional_blocks.html#B58) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C7.1, C10.2, C11.2, C12.2, C13.2, C14.2, C16.2, C21.2, D2.2, D6.2 and 141 more in the pin evidence |
| 1 | V_BATT | C8.1, C15.1, C17.1, D7.A, MEAS1.2, MEAS1.4 (2), U4.1 (IN), U4.3 (EN), U7.2 (CELL), U7.3 (VDD), U10.10 (VBAT), U10.9 (VBAT) |

## J14 · ESP32 enable

ESP32_EN and ground allow control of the ESP32 enable line.

[Highlight B59](functional_blocks.html#B59) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ESP32_EN | C12.1, Q2.3 (C), R20.1, U5.3 (EN) |
| 2 | GND | C1.2, C2.2, C7.1, C10.2, C11.2, C12.2, C13.2, C14.2, C16.2, C21.2, D2.2, D6.2 and 141 more in the pin evidence |

## J15 · Receiver serial 1

ESP16 and ESP17 reach U3 via R2. U1 shares both serial signals.

[Highlight B60](functional_blocks.html#B60) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ESP_I16/ZED-TXO1 | R2.P5 (2), U5.27 (IO16), U1.12 (X0) |
| 2 | ESP_O17/ZED-RXI1 | R2.P6 (2), R19.2, U1.1 (Y0) |

## J1 · GNSS status

Fence and RTK status reach U3 through R4. Check the 3.3V rail.

[Highlight B61](functional_blocks.html#B61) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C2.1, C7.2, C10.1, C11.1, C13.1, C14.1, C16.1, J2.1, J4.2, J12.4, J13.2, J17.2 and 22 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C7.1, C10.2, C11.2, C12.2, C13.2, C14.2, C16.2, C21.2, D2.2, D6.2 and 141 more in the pin evidence |
| 2 | ZED_FENCE_STAT | R4.P5 (2) |
| 3 | ZED_RTK_STAT | R4.P6 (2) |

## J11 · Receiver serial 2

ZED-RXI2 and ZED-TXO2 share J9 and reach U3 via R4. Check VOUT.

[Highlight B62](functional_blocks.html#B62) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C7.1, C10.2, C11.2, C12.2, C13.2, C14.2, C16.2, C21.2, D2.2, D6.2 and 141 more in the pin evidence |
| 4 | VOUT | J9.1, C6.1, C20.1, Q1.D2 (D), R22.2, U2.1 (IN), U2.3 (EN) |
| 2 | ZED-RXI2 | J9.3, R4.P7 (2) |
| 3 | ZED-TXO2 | J9.2, R4.P8 (2) |

## J12 · Selectable data

J2 parallels EXTERNAL_DATA_IN and OUT. U1 selects serial, I2C, analog or timing paths. Check MUX_A and MUX_B.

[Highlight B63](functional_blocks.html#B63) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C2.1, C7.2, C10.1, C11.1, C13.1, C14.1, C16.1, J1.4, J2.1, J4.2, J13.2, J17.2 and 22 more in the pin evidence |
| 2 | EXTERNAL_DATA_IN | J2.3, U1.3 (Y) |
| 3 | EXTERNAL_DATA_OUT | J2.2, U1.13 (X) |
| 1 | GND | C1.2, C2.2, C7.1, C10.2, C11.2, C12.2, C13.2, C14.2, C16.2, C21.2, D2.2, D6.2 and 141 more in the pin evidence |

## J7 · Panel contacts

Charge indicator resistor, setup button, POWER_BTN and ground also reach the panel flex.

[Highlight B64](functional_blocks.html#B64) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | CHG_LED_RES | JP2.2, R1.1 |
| 3 | ESP_14/SETUP_BUTTON | C21.1, JP2.4, U5.13 (SCK2/IOA14) |
| 1 | GND | C1.2, C2.2, C7.1, C10.2, C11.2, C12.2, C13.2, C14.2, C16.2, C21.2, D2.2, D6.2 and 141 more in the pin evidence |
| 4 | POWER_BTN | JP2.5, S1.1, C23.1, D1.C, JP1.2, R31.1 |

## J6 · GNSS setup

TX ready, D_SEL, reset, PPS and SAFE provide receiver control and status. Verify resistor paths and boot state.

[Highlight B65](functional_blocks.html#B65) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ESP_I34/ZED_TX_READY | R3.P5 (2), U5.6 (IA34) |
| 2 | ZED_D_SEL | R3.P6 (2) |
| 5 | ZED_PPS_STAT | R9.P8 (2), U1.14 (X1) |
| 3 | ZED_~{RESET} | R3.P7 (2) |
| 4 | ZED_~{SAFE} | R3.P8 (2) |
