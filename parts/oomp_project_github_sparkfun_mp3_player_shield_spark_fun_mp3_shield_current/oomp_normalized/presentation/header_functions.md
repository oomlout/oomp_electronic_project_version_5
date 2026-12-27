# Spark Fun MP3 Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U2 · Arduino SPI

U7 buffers SCK, MOSI, selects and MP3 reset. MISO and DREQ return directly. SJ1 and SJ2 gate auxiliary signals.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| D4 | 5V-GPIO1 | SJ1.2 |
| D3 | 5V-MIDI-RX | SJ2.1 |
| D11 | 5V-MOSI | J1.4, U7.3 (1A) |
| D6 | 5V-MP3-CS | U7.9 (4A) |
| D7 | 5V-MP3-DCS | U7.11 (5A) |
| D8 | 5V-MP3-RST | U7.14 (6A) |
| D13 | 5V-SCK | J1.3, U7.7 (3A) |
| D9 | 5V-SD-CS | U7.5 (2A) |
| RES | ARST | S2.3 (2) |
| GND@0 | GND | C1.C (-), C2.2, C3.1, C4.2, C5.2, C6.C (-), C7.2, C8.1, C9.1, C10.2, C11.2, C12.2 and 34 more in the pin evidence |
| GND@1 | GND | C1.C (-), C2.2, C3.1, C4.2, C5.2, C6.C (-), C7.2, C8.1, C9.1, C10.2, C11.2, C12.2 and 34 more in the pin evidence |
| GND@2 | GND | C1.C (-), C2.2, C3.1, C4.2, C5.2, C6.C (-), C7.2, C8.1, C9.1, C10.2, C11.2, C12.2 and 34 more in the pin evidence |
| D12 | MISO | J1.1, U3.30 (S0), U6.7 (DO) |
| D2 | MP3-DREQ | U3.8 (DREQ) |
| 5V | VCC | J1.2, U1.1 (IN), U1.3 (EN) |
| D5 | unconnected-(U2-*D5-PadD5) | — |
| D10 | unconnected-(U2-*D10-PadD10) | — |
| 3.3V | unconnected-(U2-Pad3.3V) | — |
| A0 | unconnected-(U2-PadA0) | — |
| A1 | unconnected-(U2-PadA1) | — |
| A2 | unconnected-(U2-PadA2) | — |
| A3 | unconnected-(U2-PadA3) | — |
| A4 | unconnected-(U2-PadA4) | — |
| A5 | unconnected-(U2-PadA5) | — |
| AREF | unconnected-(U2-PadAREF) | — |
| IOREF | unconnected-(U2-PadIOREF) | — |
| RX | unconnected-(U2-PadRX) | — |
| SCL | unconnected-(U2-PadSCL) | — |
| SDA | unconnected-(U2-PadSDA) | — |
| TX | unconnected-(U2-PadTX) | — |
| VIN | unconnected-(U2-PadVIN) | — |

## J1 · SPI row

MOSI and SCK feed U7. MISO returns from U3 and U6. The open reset pad prevents a complete ISP connection.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 5V-MOSI | U2.D11 (*D11), U7.3 (1A) |
| 3 | 5V-SCK | U2.D13, U7.7 (3A) |
| 6 | GND | C1.C (-), C2.2, C3.1, C4.2, C5.2, C6.C (-), C7.2, C8.1, C9.1, C10.2, C11.2, C12.2 and 36 more in the pin evidence |
| 1 | MISO | U2.D12, U3.30 (S0), U6.7 (DO) |
| 2 | VCC | U1.1 (IN), U1.3 (EN), U2.5V |
| 5 | unconnected-(J1-Pad5) | — |

## JP3 · Audio extension

Jack contacts after SJ3 to SJ5. Check GBUF versus GND selection before using the sleeve.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | Net-(JP1-LEFT) | JP1.TIP (LEFT), SJ3.2 |
| 1 | Net-(JP1-PadSLEEVE) | JP1.SLEEVE, SJ5.2 |
| 2 | Net-(JP1-RIGHT) | JP1.RING (RIGHT), SJ4.2 |
