# Adafruit tftcaptouchshield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U$17 · Arduino display and touch

Check the ICSP routing links for display SPI. SCL and SDA serve the touch path.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5V | +5V | C5.1, IC4.1 (VIN), IC4.3 (EN), R1.1, R2.1, R3.1, R4.1, SJ4.3 |
| 3V | 3V | — |
| D4 | CARDCS | R8.1, U3.5 (2A) |
| D5 | D5 | D5.1 |
| D7 | D7 | D7.2 |
| GND | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC4.2 (GND), IC5.1 (GND), Q4.2 (S), SW1.A (P), SW1.A' (P1), U$2.43 (GND), U$2.48 (GND) and 7 more in the pin evidence |
| GND@1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC4.2 (GND), IC5.1 (GND), Q4.2 (S), SW1.A (P), SW1.A' (P1), U$2.43 (GND), U$2.48 (GND) and 7 more in the pin evidence |
| GND@2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC4.2 (GND), IC5.1 (GND), Q4.2 (S), SW1.A (P), SW1.A' (P1), U$2.43 (GND), U$2.48 (GND) and 7 more in the pin evidence |
| GND@3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC4.2 (GND), IC5.1 (GND), Q4.2 (S), SW1.A (P), SW1.A' (P1), U$2.43 (GND), U$2.48 (GND) and 7 more in the pin evidence |
| SCK | Net-(ICSP_CLK0-Pad2) | ICSP_CLK0.2 |
| MOSI | Net-(ICSP_SI0-Pad2) | ICSP_SI0.2 |
| MISO | Net-(ICSP_SO0-Pad2) | ICSP_SO0.2 |
| D11 | Net-(SJ1-Pad1) | SJ1.1 |
| D12 | Net-(SJ2-Pad1) | SJ2.1 |
| D13 | Net-(SJ3-Pad1) | SJ3.1 |
| A4 | Net-(U$17-A4/SDA) | SDA_A4.1 |
| A5 | Net-(U$17-A5/SCL) | SCL_A5.1 |
| SCL | SCL | Q2.3 (D), R13.1, SCL_A5.2 |
| SDA | SDA | Q3.3 (D), R14.2, SDA_A4.2 |
| D10 | TFT_CS | U3.9 (4A) |
| D9 | TFT_DC | U3.7 (3A) |
| IOREF | VCCIO | R8.2, R9.2, R13.2, R14.1, SJ4.2 |
| VIN | VIN | — |
| 5V_ICSP | unconnected-(U$17-5V-Pad5V_ICSP) | — |
| A0 | unconnected-(U$17-PadA0) | — |
| A1 | unconnected-(U$17-PadA1) | — |
| A2 | unconnected-(U$17-PadA2) | — |
| A3 | unconnected-(U$17-PadA3) | — |
| AREF | unconnected-(U$17-PadAREF) | — |
| D0 | unconnected-(U$17-PadD0) | — |
| D1 | unconnected-(U$17-PadD1) | — |
| D2 | unconnected-(U$17-PadD2) | — |
| D3 | unconnected-(U$17-PadD3) | — |
| D6 | unconnected-(U$17-PadD6) | — |
| D8 | unconnected-(U$17-PadD8) | — |
| RESERVED | unconnected-(U$17-PadRESERVED) | — |
| RESET_ICSP | unconnected-(U$17-RST-PadRESET_ICSP) | — |
| RESET | ~{RESET} | D1.C, SW1.B (S), SW1.B' (S1) |
