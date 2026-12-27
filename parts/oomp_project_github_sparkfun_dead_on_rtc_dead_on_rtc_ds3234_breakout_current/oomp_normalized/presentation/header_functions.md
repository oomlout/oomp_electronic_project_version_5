# Dead On RTC DS3234 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · SPI access

Access the synchronous serial bus · Exposes GND, INT/SQW, MISO, MOSI, SCLK, SS, VCC · connects to U1 DS3234

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | GND | BAT1.GND (-), C1.1, U1.10 (GND), U1.11 (GND), U1.12 (GND), U1.13 (GND), U1.14 (GND), U1.15 (GND), U1.2 (GND), U1.7 (GND), U1.8 (GND), U1.9 (GND) |
| 5 | INT/SQW | R1.2, U1.5 (INT/SQW) |
| 3 | MISO | U1.19 (DOUT) |
| 2 | MOSI | U1.17 (DIN) |
| 4 | SCLK | U1.18 (SCLK), U1.20 (SCLK) |
| 1 | SS | U1.1 (CS) |
| 6 | VCC | C1.2, R1.1, U1.4 (VCC) |
