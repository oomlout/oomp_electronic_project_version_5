# Qwiic Pocket Dev ESP32 C6 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Digital I/O

Connect external digital inputs or outputs · Exposes 3.3V, GND, IO2, IO3, IO4, IO5 · connects to U1 ESP32-C6-MINI-1

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, I2C0.2, J4.2, PWR0.2, R11.2, R12.2, U1.3 (3V3), U2.5 (OUT) |
| 1 | GND | BOOT0.1, BOOT0.2 (1), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, J1.GND, J1.GND2 (GND), J4.1, J5.1 (-) and 42 more in the pin evidence |
| 3 | IO2 | U1.5 (IO2) |
| 4 | IO3 | U1.6 (IO3) |
| 5 | IO4 | U1.9 (MTMS/LP_RX/IO4) |
| 6 | IO5 | U1.10 (MTDI/LP_TX/IO5) |

## J3 · UART serial

Connect serial transmit and receive lines · Exposes IO16/TX, IO17/RX, IO18, IO19, V_BATT, V_USB · connects to U1 ESP32-C6-MINI-1

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | IO16/TX | U1.31 (TX0/IO16) |
| 4 | IO17/RX | U1.30 (RX0/IO17) |
| 5 | IO18 | U1.24 (SDIO_CMD/IO18) |
| 6 | IO19 | U1.25 (SDIO_CLK/IO19) |
| 1 | V_BATT | C4.1, J5.2 (+), Q1.3 (D), R13.2, U3.3 (VBAT) |
| 2 | V_USB | C3.1, D3.A, J1.VBUS1 (VBUS), J1.VBUS2 (VBUS), Q1.1 (G), R7.2, R9.2, U3.4 (VIN) |
