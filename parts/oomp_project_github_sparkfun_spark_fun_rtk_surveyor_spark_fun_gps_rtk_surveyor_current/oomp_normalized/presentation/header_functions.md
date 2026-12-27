# Spark Fun GPS RTK Surveyor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J17 · I2C expansion

ESP21/SDA and ESP22/SCL share the Qwiic pair with J4 and the internal connector.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, C4.1, C5.2, C7.2, C10.1, C11.1, C13.1, C14.1, C16.1, J1.4, J2.1, J4.2 and 14 more in the pin evidence |
| 3 | ESP_21/SDA | J4.3, J13.3, R9.P6 (2), U1.33 (SDA/IO21), U7.8 (SDA) |
| 4 | ESP_22/SCL | J4.4, J13.4, R9.P7 (2), U1.36 (SCL/IO22), U7.7 (SCL) |
| 1 | GND | C1.2, C2.2, C4.2, C5.1, C6.2, C7.1, C10.2, C11.2, C12.2, C13.2, C14.2, C16.2 and 132 more in the pin evidence |

## J10 · Battery rail

V_BATT and GND join the fuel gauge path. Verify charging and the link to J8.

[Highlight B48](functional_blocks.html#B48) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C4.2, C5.1, C6.2, C7.1, C10.2, C11.2, C12.2, C13.2, C14.2, C16.2 and 132 more in the pin evidence |
| 1 | V_BATT | C17.1, U4.1 (IN), U4.3 (EN), C8.1, C15.1, D7.A, MEAS1.2, MEAS1.4 (2), U7.2 (CELL), U7.3 (VDD), U10.10 (VBAT), U10.9 (VBAT) |

## J14 · ESP32 enable

ESP32_EN and ground allow control of the ESP32 enable line.

[Highlight B49](functional_blocks.html#B49) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ESP32_EN | C12.1, Q2.3 (C), R20.1, U1.3 (EN) |
| 2 | GND | C1.2, C2.2, C4.2, C5.1, C6.2, C7.1, C10.2, C11.2, C12.2, C13.2, C14.2, C16.2 and 132 more in the pin evidence |

## J15 · Receiver serial 1

ZED-RXI1 and ZED-TXO1 also reach the serial selector. Check the switch state.

[Highlight B50](functional_blocks.html#B50) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | ZED-RXI1 | R9.P5 (2), SERIAL1_CONNECTION0.5 |
| 1 | ZED-TXO1 | R3.2, SERIAL1_CONNECTION0.2 |

## J1 · GNSS status

Fence and RTK status reach U3 through R4. Check the 3.3V rail.

[Highlight B51](functional_blocks.html#B51) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C2.1, C4.1, C5.2, C7.2, C10.1, C11.1, C13.1, C14.1, C16.1, J2.1, J4.2, J12.4 and 14 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C4.2, C5.1, C6.2, C7.1, C10.2, C11.2, C12.2, C13.2, C14.2, C16.2 and 132 more in the pin evidence |
| 2 | ZED_FENCE_STAT | R4.P1 (1) |
| 3 | ZED_RTK_STAT | D3.C, R4.P2 (1) |

## J11 · Receiver serial 2

ZED-RXI2 and ZED-TXO2 share J9 and reach U3 via R4. Check 5V.

[Highlight B52](functional_blocks.html#B52) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 5V | C6.1, J7.1 (2), J9.1, U2.1 (IN), U2.3 (EN) |
| 1 | GND | C1.2, C2.2, C4.2, C5.1, C6.2, C7.1, C10.2, C11.2, C12.2, C13.2, C14.2, C16.2 and 132 more in the pin evidence |
| 2 | ZED-RXI2 | J9.3, R4.P3 (1), BLUETOOTH_BROADCAST0.4 |
| 3 | ZED-TXO2 | J9.2, R4.P4 (1), BLUETOOTH_BROADCAST0.1 |

## J12 · Selectable data

J2 shares these contacts. ZED_CONTROL selects serial or reset and PPS. Check SERIAL1_CONNECTION before use.

[Highlight B53](functional_blocks.html#B53) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C2.1, C4.1, C5.2, C7.2, C10.1, C11.1, C13.1, C14.1, C16.1, J1.4, J2.1, J4.2 and 14 more in the pin evidence |
| 2 | EXTERNAL_SERIAL1_RXI/ZED_~{RESET} | J2.3, ZED_CONTROL0.5 |
| 3 | EXTERNAL_SERIAL1_TXO/PPS | J2.2, ZED_CONTROL0.2 |
| 1 | GND | C1.2, C2.2, C4.2, C5.1, C6.2, C7.1, C10.2, C11.2, C12.2, C13.2, C14.2, C16.2 and 132 more in the pin evidence |

## J18 · GNSS setup

TX ready, D_SEL, reset, PPS and SAFE provide receiver control and status. Verify resistor paths and boot state.

[Highlight B54](functional_blocks.html#B54) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ESP_26/ZED_TX_READY | R9.P8 (2), U1.11 (DAC2/IOA26) |
| 2 | ESP_27/ZED_~{RESET} | R2.P5 (2), U1.12 (IOA27), ZED_CONTROL0.4 |
| 5 | ZED_D_SEL | R2.P7 (2) |
| 4 | ZED_PPS_STAT | R2.P8 (2), R11.2, ZED_CONTROL0.1 |
| 3 | ZED_~{SAFE} | R2.P6 (2) |
