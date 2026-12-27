# SparkFun IoT RedBoard - ESP32-P4 & ESP32-C5 (WiFi/BLE) · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J10 · Shared buses

IO7 to IO10 carry SPI. IO26/27 share I2C with J1 and both flex connectors. Check 3.3V_P.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | 3.3V_P | H1.3.3V, H1.AREF, H1.IOREF, J1.2 (Pin_2), J5.1 (Pin_1), J6.1 (Pin_1), J8.5 (Pin_5), J8.7 (Pin_7), JP7.2 (B), Q1.2 (S), C56.1, U6.5 (VOUT) |
| 7 | GND | C6.2, C7.2, C8.2, C9.2, C12.2, C18.2, C19.2, C20.2, C21.2, C22.2, C23.2, C24.2 and 103 more in the pin evidence |
| 1 | IO5 | U1.5 (MTDO/IOT5), H1.D8 |
| 2 | IO6 | U1.6 (IOT6), H1.D9 (*D9) |
| 3 | IO7/CS | U1.7 (IOT7), H1.D10 (*D10/~{CS}) |
| 4 | IO8/PICO | U1.8 (IOT8), H1.D11 (*D11/PICO) |
| 6 | IO9/SCK | U1.10 (IOT9), H1.D13 (D13/SCK) |
| 5 | IO10/POCI | U1.11 (IOT10), H1.D12 (D12/POCI) |
| 9 | IO26/SDA | U1.55 (USB1_D-/IO26), H1.D18 (D18/SDA), J1.3 (Pin_3), J5.2 (Pin_2), J6.2 (Pin_2), R40.1, U8.8 (SDA) |
| 10 | IO27/SCL | U1.56 (USB1_D+/IO27), H1.D19 (D19/SCL), J1.4 (Pin_4), J5.3 (Pin_3), J6.3 (Pin_3), R39.1, U8.7 (SCL) |

## J13 · C5 programming

C5_RX and C5_TX reach U3. DTR and RTS drive Q2 and Q3 to control boot and reset.

[Highlight B67](functional_blocks.html#B67) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C6.1, C18.1, C19.1, C20.1, C21.1, C22.1, C24.1, C40.1, C41.1, C42.1, C43.1, C44.1 and 31 more in the pin evidence |
| 3 | C5_RX | U3.24 (UART0_RX/IO12) |
| 2 | C5_TX | U3.25 (UART0_TX/IO11) |
| 5 | DTR | Q2.2 (E), R49.1 |
| 6 | GND | C6.2, C7.2, C8.2, C9.2, C12.2, C18.2, C19.2, C20.2, C21.2, C22.2, C23.2, C24.2 and 103 more in the pin evidence |
| 1 | RTS | Q3.2 (E), R50.1 |

## J7 · Analog row

IOA49 to IOA54 join U1 and H1 in reverse numeric pin order.

[Highlight B68](functional_blocks.html#B68) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | IOA49 | U1.92 (IOA49), H1.A5 |
| 5 | IOA50 | U1.93 (IOA50), H1.A4 |
| 4 | IOA51 | U1.94 (IOA51), H1.A3 |
| 3 | IOA52 | U1.95 (IOA52), H1.A2 |
| 2 | IOA53 | U1.97 (IOA53), H1.A1 |
| 1 | IOA54 | U1.98 (IOA54), H1.A0 |

## J8 · Power and reset

VIN, 5V and 3.3V_P repeat at H1. Reset reaches U1. Check JP5 before using LED_DO from D5.

[Highlight B69](functional_blocks.html#B69) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V_P | H1.3.3V, H1.AREF, H1.IOREF, J1.2 (Pin_2), J5.1 (Pin_1), J6.1 (Pin_1), J10.8 (Pin_8), JP7.2 (B), Q1.2 (S), C56.1, U6.5 (VOUT) |
| 7 | 3.3V_P | H1.3.3V, H1.AREF, H1.IOREF, J1.2 (Pin_2), J5.1 (Pin_1), J6.1 (Pin_1), J10.8 (Pin_8), JP7.2 (B), Q1.2 (S), C56.1, U6.5 (VOUT) |
| 4 | 5V | H1.5V, C3.1, D4.2 (A), D7.1 (K), D8.1 (K), D10.1 (K), U9.4 (VIN), U11.6 (VIN2) |
| 2 | GND | C6.2, C7.2, C8.2, C9.2, C12.2, C18.2, C19.2, C20.2, C21.2, C22.2, C23.2, C24.2 and 102 more in the pin evidence |
| 3 | GND | C6.2, C7.2, C8.2, C9.2, C12.2, C18.2, C19.2, C20.2, C21.2, C22.2, C23.2, C24.2 and 102 more in the pin evidence |
| 8 | LED_DO | JP5.2 (B), H1.NC/LEDO |
| 1 | VIN | H1.VIN, J3.PWR, C52.1, U10.3 (VI) |
| 6 | ~{RST} | C50.1, R26.1, SW1.2, U1.103 (CHIP_PU), H1.~{RESET} |

## J9 · Digital row

UART0 TX and RX on IO37 and IO38 join U1 and H1 with IO0 through IO4 and IO11.

[Highlight B70](functional_blocks.html#B70) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | IO0 | U1.104 (XTAL_32K-/IO0), H1.D3 (*D3) |
| 5 | IO1 | U1.1 (XTAL_32K+/IO1), H1.D4 |
| 6 | IO2 | U1.2 (MTCK/IOT2), H1.D5 (*D5) |
| 7 | IO3 | U1.3 (MTDI/IOT3), H1.D6 (*D6) |
| 8 | IO4 | U1.4 (MTMS/IOT4), H1.D7 |
| 3 | IO11 | U1.12 (IOT11), H1.D2 |
| 2 | IO37/UART0_TX | U1.69 (UART0_TX/IO37), H1.D1 (D1/TX) |
| 1 | IO38/UART0_RX | U1.70 (UART0_RX/IO38), H1.D0 (D0/RX) |

## H1 · RedBoard expansion

The 32 through-hole contacts repeat J7 to J10. IO37/38 carry UART0, IO7 to IO10 SPI and IO26/27 I2C. Check VIN and 3.3V_P.

[Highlight B71](functional_blocks.html#B71) · Physical role `connector/header/redboard`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3.3V | 3.3V_P | J1.2 (Pin_2), J5.1 (Pin_1), J6.1 (Pin_1), J8.5 (Pin_5), J8.7 (Pin_7), J10.8 (Pin_8), JP7.2 (B), Q1.2 (S), C56.1, U6.5 (VOUT) |
| AREF | 3.3V_P | J1.2 (Pin_2), J5.1 (Pin_1), J6.1 (Pin_1), J8.5 (Pin_5), J8.7 (Pin_7), J10.8 (Pin_8), JP7.2 (B), Q1.2 (S), C56.1, U6.5 (VOUT) |
| IOREF | 3.3V_P | J1.2 (Pin_2), J5.1 (Pin_1), J6.1 (Pin_1), J8.5 (Pin_5), J8.7 (Pin_7), J10.8 (Pin_8), JP7.2 (B), Q1.2 (S), C56.1, U6.5 (VOUT) |
| 5V | 5V | J8.4 (Pin_4), C3.1, D4.2 (A), D7.1 (K), D8.1 (K), D10.1 (K), U9.4 (VIN), U11.6 (VIN2) |
| GND | GND | C6.2, C7.2, C8.2, C9.2, C12.2, C18.2, C19.2, C20.2, C21.2, C22.2, C23.2, C24.2 and 103 more in the pin evidence |
| D3 | IO0 | U1.104 (XTAL_32K-/IO0), J9.4 (Pin_4) |
| D4 | IO1 | U1.1 (XTAL_32K+/IO1), J9.5 (Pin_5) |
| D5 | IO2 | U1.2 (MTCK/IOT2), J9.6 (Pin_6) |
| D6 | IO3 | U1.3 (MTDI/IOT3), J9.7 (Pin_7) |
| D7 | IO4 | U1.4 (MTMS/IOT4), J9.8 (Pin_8) |
| D8 | IO5 | U1.5 (MTDO/IOT5), J10.1 (Pin_1) |
| D9 | IO6 | U1.6 (IOT6), J10.2 (Pin_2) |
| D10 | IO7/CS | U1.7 (IOT7), J10.3 (Pin_3) |
| D11 | IO8/PICO | U1.8 (IOT8), J10.4 (Pin_4) |
| D13 | IO9/SCK | U1.10 (IOT9), J10.6 (Pin_6) |
| D12 | IO10/POCI | U1.11 (IOT10), J10.5 (Pin_5) |
| D2 | IO11 | U1.12 (IOT11), J9.3 (Pin_3) |
| D18 | IO26/SDA | U1.55 (USB1_D-/IO26), J1.3 (Pin_3), J5.2 (Pin_2), J6.2 (Pin_2), J10.9 (Pin_9), R40.1, U8.8 (SDA) |
| D19 | IO27/SCL | U1.56 (USB1_D+/IO27), J1.4 (Pin_4), J5.3 (Pin_3), J6.3 (Pin_3), J10.10 (Pin_10), R39.1, U8.7 (SCL) |
| D1 | IO37/UART0_TX | U1.69 (UART0_TX/IO37), J9.2 (Pin_2) |
| D0 | IO38/UART0_RX | U1.70 (UART0_RX/IO38), J9.1 (Pin_1) |
| A5 | IOA49 | U1.92 (IOA49), J7.6 (Pin_6) |
| A4 | IOA50 | U1.93 (IOA50), J7.5 (Pin_5) |
| A3 | IOA51 | U1.94 (IOA51), J7.4 (Pin_4) |
| A2 | IOA52 | U1.95 (IOA52), J7.3 (Pin_3) |
| A1 | IOA53 | U1.97 (IOA53), J7.2 (Pin_2) |
| A0 | IOA54 | U1.98 (IOA54), J7.1 (Pin_1) |
| NC/LEDO | LED_DO | JP5.2 (B), J8.8 (Pin_8) |
| VIN | VIN | J3.PWR, J8.1 (Pin_1), C52.1, U10.3 (VI) |
| ~{RESET} | ~{RST} | C50.1, R26.1, SW1.2, U1.103 (CHIP_PU), J8.6 (Pin_6) |
