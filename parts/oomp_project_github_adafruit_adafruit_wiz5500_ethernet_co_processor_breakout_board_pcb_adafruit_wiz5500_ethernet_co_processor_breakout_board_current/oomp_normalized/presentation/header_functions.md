# Adafruit Wiz5500 Ethernet Co Processor Breakout Board · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · SPI access

Access the synchronous serial bus · Exposes 3.3V, CS, GND, IRQ, MISO_MCU, MOSI, RST and more · connects to U1 74HC4050PWR / U$1 W5500

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C14.1, C15.1, FB2.1 (P$1), IC1.5 (VCC), R3.2, R5.1, R6.1, R7.1, U$1.28 (VDD), U1.1 (VCC), U2.5 (OUT), X1.10 (LED1_K) and 1 more in the pin evidence |
| 7 | CS | R15.1, U1.9 (4A) |
| 3 | GND | C1.2, C2.2, C14.2, C15.2, C16.2, FB1.1 (P$1), IC1.3 (GND), SJ1.2, SJ2.2, SJ3.2, U$1.23 (RSVD(GND)), U$1.29 (GND) and 4 more in the pin evidence |
| 8 | IRQ | R3.1, U$1.36 (INTN) |
| 5 | MISO_MCU | IC1.4 (Y) |
| 6 | MOSI | U1.3 (1A) |
| 9 | RST | R8.2, U1.14 (6A) |
| 4 | SCK | U1.5 (2A) |
| 1 | VIN | C16.1, R8.1, R15.2, U2.1 (IN), U2.3 (EN) |
