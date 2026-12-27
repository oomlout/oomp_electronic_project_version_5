# Adafruit Air Lift Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · SPI access + UART serial

Exposes 3.3V, CS, ESP_BUSY, ESP_TX, GND, GPIO0, MISO and more · connects to U2 74AHC4050 / X1 ESP32_WROOM32

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, C4.1, C5.1, IC1.5 (VCC), Q3.1 (G), R2.8 (2), U1.5 (OUT), U2.1 (VCC), X1.2 (3.3V) |
| 7 | CS | R2.6 (2), U2.5 (2A) |
| 8 | ESP_BUSY | X1.9 (IO33/A1_5/X32N) |
| 12 | ESP_TX | X1.35 (TXD0) |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC1.3 (GND), R6.1, R6.2 (1), R6.3 (1), R6.4 (1), R6.6 (2), U1.2 (GND) and 5 more in the pin evidence |
| 10 | GPIO0 | Q3.3 (D), R2.4 (1) |
| 5 | MISO | IC1.4 (Y) |
| 6 | MOSI | U2.7 (3A) |
| 9 | RESET | R2.7 (2), U2.3 (1A) |
| 11 | RXD | U2.14 (6A) |
| 4 | SCK | U2.11 (5A) |
| 1 | VIN | C2.1, R2.2 (1), R2.3 (1), R2.5 (2), U1.1 (IN), U1.3 (EN) |
