# Adafruit MCP2222 Breakout - General Purpose USB to GPIO/SPI/I2C - Stemma QT / Qwiic · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes +3V3, +5V, GND, GP4, GP5, SCL, SDA and more · connects to IC1 MCP2222-I/REB / CONN1 STEMMA_I2C_QT

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | +3V3 | C9.1, C10.1, SW1.O1, SW1.O2, U2.5 (OUT) |
| 1 | +5V | C1.1, R4.1, SW1.S1, U2.1 (IN), U2.3 (EN), X6.A4B9 (VBUS), X6.B4A9 (VBUS) |
| 2 | GND | C1.2, C2.2, C6.2, C9.2, C10.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.14 (GND), IC1.EP, LED1.C, R1.2 and 5 more in the pin evidence |
| 8 | GP4 | IC1.17 (IO4/GPIO4/CS0/ALRT2/USBCFG) |
| 7 | GP5 | IC1.16 (IO5/GPIO5/ALRT3/SPIA/USBSPND) |
| 5 | SCL | CONN1.4 (SCL), IC1.20 (SCL), R9.5 (2) |
| 6 | SDA | CONN1.3 (SDA), IC1.19 (SDA), R9.6 (2) |
| 9 | VCC | C6.1, CONN1.2 (V+), IC1.13 (VDD), R3.1, R9.1, R9.2 (1), R9.3 (1), R9.4 (1), SW1.P1 |
| 4 | ~{RST} | IC1.15 (~{RST}), R9.8 (2) |

## JP1 · SPI access + UART serial

Exposes GP0, GP1, GP2, GP3, MISO, MOSI, RX and more · connects to IC1 MCP2222-I/REB

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GP0 | IC1.12 (IO0/GPIO0/CS3/ALRT0/CTS) |
| 5 | GP1 | IC1.11 (IO1/GPIO1/CS2/RTS/I2CA) |
| 4 | GP2 | IC1.8 (IO2/GPIO2/CS1/ALRT1/RXA) |
| 3 | GP3 | IC1.18 (IO3/GPIO3/CLKO/TXA/I2CTO) |
| 8 | MISO | IC1.2 (MISO) |
| 9 | MOSI | IC1.1 (MOSI) |
| 1 | RX | IC1.10 (RX) |
| 7 | SCK | IC1.3 (SCK) |
| 2 | TX | IC1.9 (TX) |
