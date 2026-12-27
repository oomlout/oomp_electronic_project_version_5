# SparkFun Qwiic Pro Mini - ESP32 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · ESP32 pins and rails

GPIO 25, 26, 32 to 35 and 37 to 39 accompany VCC, +3.3V and ground.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | +3.3V | C6.1, J5.2 (Pin_2), JP1.2 (B), R1.1, R3.1, R4.1, U1.3 (VDD), U2.5 (VOUT) |
| 2 | ESP_25A | U1.15 (IOA25) |
| 1 | ESP_26A | U1.16 (IOA26) |
| 4 | ESP_32A | U1.12 (IOA32) |
| 3 | ESP_33A | U1.13 (IOA33) |
| 8 | ESP_34A | U1.9 (IA34) |
| 9 | ESP_35A | U1.10 (IA35) |
| 5 | ESP_37A | U1.5 (IA37) |
| 6 | ESP_38A | U1.6 (IA38) |
| 7 | ESP_39A | U1.7 (IA39) |
| 11 | GND | C1.2, C2.2, C3.2, C6.2, D1.1 (K), D2.1 (K), J1.5 (Pin_5), J1.6 (Pin_6), J3.9 (Pin_9), J5.1 (Pin_1), SW1.2, SW2.2 and 31 more in the pin evidence |
| 12 | VCC | C1.1, C2.1, J1.4 (Pin_4), U2.1 (VIN), U2.3 (EN) |

## J3 · ESP32 pins and reset

GPIO 4, 7, 8, 13, 14, 19 to 22 and 27 accompany reset and ground.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | ESP_4A | U1.24 (IOA4) |
| 12 | ESP_7 | U1.27 (IO7) |
| 11 | ESP_8 | U1.28 (IO8) |
| 6 | ESP_13A | U1.20 (IOA13) |
| 7 | ESP_14A | U1.18 (IOA14) |
| 3 | ESP_19 | U1.33 (IO19) |
| 4 | ESP_20 | U1.26 (IO20) |
| 1 | ESP_21 | U1.35 (IO21) |
| 2 | ESP_22 | U1.34 (IO22) |
| 8 | ESP_27A | U1.17 (IOA27) |
| 9 | GND | C1.2, C2.2, C3.2, C6.2, D1.1 (K), D2.1 (K), J1.5 (Pin_5), J1.6 (Pin_6), J2.11 (Pin_11), J5.1 (Pin_1), SW1.2, SW2.2 and 31 more in the pin evidence |
| 10 | ~{RESET} | C3.1, R1.2, SW1.1, U1.8 (EN) |

## J1 · UART serial

Connect serial transmit and receive lines · Exposes ESP_1/TX, ESP_3/RX, GND, VCC · connects to U1 ESP32-PICO-V3-02

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | ESP_1/TX | U1.31 (TXD0/IO1) |
| 3 | ESP_3/RX | U1.30 (RXD0/IO3) |
| 5 | GND | C1.2, C2.2, C3.2, C6.2, D1.1 (K), D2.1 (K), J2.11 (Pin_11), J3.9 (Pin_9), J5.1 (Pin_1), SW1.2, SW2.2, U1.1 (GND) and 30 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C6.2, D1.1 (K), D2.1 (K), J2.11 (Pin_11), J3.9 (Pin_9), J5.1 (Pin_1), SW1.2, SW2.2, U1.1 (GND) and 30 more in the pin evidence |
| 4 | VCC | C1.1, C2.1, J2.12 (Pin_12), U2.1 (VIN), U2.3 (EN) |
| 1 | unconnected-(J1-Pin_1-Pad1) | — |
