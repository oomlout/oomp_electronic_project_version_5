# Adafruit Pi Cowbell CAN Bus · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** IC1 value TJA1051T/3 conflicts with TCAN1051V symbol. Check assembly record.

## JP1 · Digital I/O

Connect external digital inputs or outputs · Exposes GND, IO0, IO1, IO2, IO3, IO4, IO5 and more · connects to CB1 PICOWBELL_THM / CONN1 STEMMA_I2C_QT

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 13 | GND | C1.2, C2.2, C5.1, C6.2, C7.1, C8.1, C10.1, C11.1, C14.2, CAN0.2, CB1.13 (GND), CB1.18 (GND) and 18 more in the pin evidence |
| 18 | GND | C1.2, C2.2, C5.1, C6.2, C7.1, C8.1, C10.1, C11.1, C14.2, CAN0.2, CB1.13 (GND), CB1.18 (GND) and 18 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C5.1, C6.2, C7.1, C8.1, C10.1, C11.1, C14.2, CAN0.2, CB1.13 (GND), CB1.18 (GND) and 18 more in the pin evidence |
| 8 | GND | C1.2, C2.2, C5.1, C6.2, C7.1, C8.1, C10.1, C11.1, C14.2, CAN0.2, CB1.13 (GND), CB1.18 (GND) and 18 more in the pin evidence |
| 1 | IO0 | CB1.1 (GPIO0) |
| 2 | IO1 | CB1.2 (GPIO1) |
| 4 | IO2 | CB1.4 (GPIO2) |
| 5 | IO3 | CB1.5 (GPIO3) |
| 6 | IO4 | CB1.6 (GPIO4), CONN1.3 (SDA) |
| 7 | IO5 | CB1.7 (GPIO5), CONN1.4 (SCL) |
| 9 | IO6 | CB1.9 (GPIO6) |
| 10 | IO7 | CB1.10 (GPIO7) |
| 11 | IO8 | CB1.11 (GPIO8) |
| 12 | IO9 | CB1.12 (GPIO9) |
| 14 | IO10 | CB1.14 (GPIO10) |
| 15 | IO11 | CB1.15 (GPIO11) |
| 16 | IO12 | CB1.16 (GPIO12) |
| 17 | IO13 | CB1.17 (GPIO13) |
| 19 | IO14 | CB1.19 (GPIO14) |
| 20 | IO15 | CB1.20 (GPIO15) |

## JP2 · SPI access

Access the synchronous serial bus · Exposes 3.3V, AD0, AD1, AD2, CAN_CS_DEFAULT, CAN_INT_DEFAULT, GND and more · connects to CB1 PICOWBELL_THM / IC2 MCP2515/ST

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C2.1, C11.2, C14.1, CB1.36 (3.3V), CONN1.2 (V+), IC1.5 (VIO), IC2.20 (VDD), R2.2, R3.2, U1.3 (~{SHDN}), U1.5 (VIN) |
| 10 | AD0 | CB1.31 (GPIO26/AD0) |
| 9 | AD1 | CB1.32 (GPIO27/AD1) |
| 7 | AD2 | CB1.34 (GPIO28/AD2) |
| 15 | CAN_CS_DEFAULT | CB1.26 (GPIO20), SJ1.1 |
| 14 | CAN_INT_DEFAULT | CB1.27 (GPIO21), SJ6.1 |
| 13 | GND | C1.2, C2.2, C5.1, C6.2, C7.1, C8.1, C10.1, C11.1, C14.2, CAN0.2, CB1.13 (GND), CB1.18 (GND) and 18 more in the pin evidence |
| 18 | GND | C1.2, C2.2, C5.1, C6.2, C7.1, C8.1, C10.1, C11.1, C14.2, CAN0.2, CB1.13 (GND), CB1.18 (GND) and 18 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C5.1, C6.2, C7.1, C8.1, C10.1, C11.1, C14.2, CAN0.2, CB1.13 (GND), CB1.18 (GND) and 18 more in the pin evidence |
| 8 | GND | C1.2, C2.2, C5.1, C6.2, C7.1, C8.1, C10.1, C11.1, C14.2, CAN0.2, CB1.13 (GND), CB1.18 (GND) and 18 more in the pin evidence |
| 19 | IO17 | CB1.22 (GPIO17) |
| 12 | IO22 | CB1.29 (GPIO22) |
| 20 | MISO | CB1.21 (GPIO16), IC2.17 (SDO) |
| 16 | MOSI | CB1.25 (GPIO19), IC2.16 (SDI) |
| 17 | SCK | CB1.24 (GPIO18), IC2.14 (SCK) |
| 1 | VBUS | CB1.40 (VBUS) |
| 6 | VREF | CB1.35 (ADC_VREF) |
| 2 | VSYS | CB1.39 (VSYS) |
| 4 | ~{EN} | CB1.37 (3.3V_EN) |
| 11 | ~{RESET} | CB1.30 (/RUN), SJ5.1, SW1.B (S), SW1.B' (S1) |

## JP5 · Control and status

Use the control or status pins · Exposes CAN_CS, CAN_RESET, SILENT, ~{CAN_INT} · connects to IC2 MCP2515/ST / R3 10K

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | CAN_CS | IC2.18 (~{CS}), R2.1, SJ1.2 |
| 3 | CAN_RESET | IC2.19 (~{RESET}), R3.1, SJ5.2 |
| 4 | SILENT | IC1.8 (S), R1.2 |
| 1 | ~{CAN_INT} | IC2.13 (~{INT}), SJ6.2 |
