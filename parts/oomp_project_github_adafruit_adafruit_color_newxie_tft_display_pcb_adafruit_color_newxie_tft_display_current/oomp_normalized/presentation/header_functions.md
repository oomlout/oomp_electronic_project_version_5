# Adafruit Color Newxie TFT Display · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · TFT SPI and light

SCK, MOSI, DC and TFTCS enter U3. BACKLIGHT reaches Q2. VIN and GND supply the circuit.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 13 | BACKLIGHT | Q2.1 (G), R8.1 |
| 14 | BACKLIGHT | Q2.1 (G), R8.1 |
| 11 | DC | U3.11 (5A) |
| 12 | DC | U3.11 (5A) |
| 3 | GND | C1.2, C2.2, C3.2, DISP2.2 (GND), DISP2.MT1 (GND), DISP2.MT2 (GND), IC1.1 (GND), Q2.2 (S), U2.2 (GND), U3.8 (GND) |
| 4 | GND | C1.2, C2.2, C3.2, DISP2.2 (GND), DISP2.MT1 (GND), DISP2.MT2 (GND), IC1.1 (GND), Q2.2 (S), U2.2 (GND), U3.8 (GND) |
| 7 | MOSI | U3.7 (3A) |
| 8 | MOSI | U3.7 (3A) |
| 5 | SCK | U3.5 (2A) |
| 6 | SCK | U3.5 (2A) |
| 10 | TFTCS | U3.3 (1A) |
| 9 | TFTCS | U3.3 (1A) |
| 1 | VIN | C2.1, U2.1 (IN), U2.3 (EN) |
| 2 | VIN | C2.1, U2.1 (IN), U2.3 (EN) |
