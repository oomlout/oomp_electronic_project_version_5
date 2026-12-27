# Spark Fun Data Logger Io T 9 DOF · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J5 · Qwiic access

QWIIC_SCL and QWIIC_SDA accompany 3.3V_SW and GND. Check power and switch state.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V_SW | C5.1, C6.1, C7.1, C18.1, C19.1, C20.1, D2.VCC, J3.4 (VCC), J4.2, J10.2, R10.2, R11.2 and 4 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 74 more in the pin evidence |
| 4 | QWIIC_SCL | J4.4, J10.4, U10.10 (4Z) |
| 3 | QWIIC_SDA | J4.3, J10.3, U10.3 (2Z) |

## J6 · SPI expansion

ESP18/SCK, ESP19/POCI and ESP23/PICO reach U1. ESP33 has no select label.

[Highlight B43](functional_blocks.html#B43) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | ESP18/SCK | R20.1, U1.30 (SCK3/IO18), U7.P13 (SCL), U8.1 (SCL/SCK) |
| 2 | ESP19/POCI | R22.1, U1.31 (POCI3/IO19), U7.P1 (SDO/SA0), U8.5 (SDO) |
| 3 | ESP23/PICO | R21.1, U1.37 (PICO3/IO23), U7.P14 (SDA/SDI/SDO), U8.16 (SDA/SDI) |
| 1 | ESP33 | U1.9 (XTAL_N/IOA33) |

## J7 · Power access

V_BATT, 3.3V and 5V are distinct. Confirm source and ground.

[Highlight B44](functional_blocks.html#B44) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C1.1, C2.1, C3.1, C4.1, C14.1, C15.1, C21.1, C22.1, C23.1, C25.1, C26.1, C27.1 and 18 more in the pin evidence |
| 3 | 5V | D6.A |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 72 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 72 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 72 more in the pin evidence |
| 1 | V_BATT | C11.1, C13.1, C30.1, D4.A, J2.2 (+), U4.2 (CELL), U4.3 (VDD), U5.3 (VBAT) |

## J8 · ESP32 I/O

ESP16/RXD and ESP17/TXD share this row with boot, reset, A0, A3 and LED lines.

[Highlight B45](functional_blocks.html#B45) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | ESP0/~{BOOT} | Q1.6 (C), S2.2, U1.25 (IOA0) |
| 3 | ESP16/RXD | U1.27 (IO16) |
| 4 | ESP17/TXD | U1.28 (IO17) |
| 2 | ESP25/LED | R6.2, U1.10 (DAC1/IOA25) |
| 1 | ESP26/RGBLED | RGB0.2, U1.11 (DAC2/IOA26) |
| 5 | ESP35/A7 | IMU_INT2.2, MAG_INT0.2, U1.7 (IA35) |
| 7 | ESP36/A0 | U1.4 (SENSOR_VP/IA36) |
| 6 | ESP39/A3 | U1.5 (SENSOR_VN/IA39) |
| 9 | ~{RESET} | C31.1, Q1.3 (C), R3.1, S1.2, U1.3 (EN), U9.12 (4E) |
