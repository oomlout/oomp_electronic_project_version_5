# Adafruit tfttouchshield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** The original display device says 1.28IN while its footprint says 2.83IN and the board legend says 2.8 inches. Verify module and connector fit.

## U$17 · Arduino display and touch

Check ICSP links. Display, touch and card have separate select signals.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5V | +5V | C5.1, IC4.1 (VIN), IC4.3 (EN), R1.1, R2.1, R3.1, R4.1, R9.2 |
| 3V | 3V | — |
| D4 | CARDCS_5V | R8.1, U3.5 (2A) |
| D7 | D7 | ICSP_SI1.2 |
| GND | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC4.2 (GND), IC5.1 (GND), Q1.E, SW1.A (P), SW1.A' (P1), U$2.43 (GND), U$2.48 (GND) and 8 more in the pin evidence |
| GND@1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC4.2 (GND), IC5.1 (GND), Q1.E, SW1.A (P), SW1.A' (P1), U$2.43 (GND), U$2.48 (GND) and 8 more in the pin evidence |
| GND@2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC4.2 (GND), IC5.1 (GND), Q1.E, SW1.A (P), SW1.A' (P1), U$2.43 (GND), U$2.48 (GND) and 8 more in the pin evidence |
| GND@3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, IC4.2 (GND), IC5.1 (GND), Q1.E, SW1.A (P), SW1.A' (P1), U$2.43 (GND), U$2.48 (GND) and 8 more in the pin evidence |
| SCK | Net-(ICSP_CLK0-Pad2) | ICSP_CLK0.2 |
| MOSI | Net-(ICSP_SI0-Pad2) | ICSP_SI0.2 |
| MISO | Net-(ICSP_SO0-Pad2) | ICSP_SO0.2 |
| D3 | Net-(PIN3-Pad2) | PIN3.2 |
| D11 | Net-(SJ1-Pad1) | SJ1.1 |
| D12 | Net-(SJ2-Pad1) | SJ2.1 |
| D13 | Net-(SJ3-Pad1) | SJ3.1 |
| RESET | Net-(SW1-S) | D1.C, SW1.B (S), SW1.B' (S1) |
| D8 | RT_CS_5V | R7.1, U3.14 (6A) |
| D10 | TFT_CS_5V | U3.9 (4A) |
| D9 | TFT_DC_5V | U3.7 (3A) |
| VIN | VIN | — |
| 5V_ICSP | unconnected-(U$17-5V-Pad5V_ICSP) | — |
| A4 | unconnected-(U$17-A4/SDA-PadA4) | — |
| A5 | unconnected-(U$17-A5/SCL-PadA5) | — |
| A0 | unconnected-(U$17-PadA0) | — |
| A1 | unconnected-(U$17-PadA1) | — |
| A2 | unconnected-(U$17-PadA2) | — |
| A3 | unconnected-(U$17-PadA3) | — |
| AREF | unconnected-(U$17-PadAREF) | — |
| D0 | unconnected-(U$17-PadD0) | — |
| D1 | unconnected-(U$17-PadD1) | — |
| D2 | unconnected-(U$17-PadD2) | — |
| D5 | unconnected-(U$17-PadD5) | — |
| D6 | unconnected-(U$17-PadD6) | — |
| IOREF | unconnected-(U$17-PadIOREF) | — |
| RESERVED | unconnected-(U$17-PadRESERVED) | — |
| SCL | unconnected-(U$17-PadSCL) | — |
| SDA | unconnected-(U$17-PadSDA) | — |
| RESET_ICSP | unconnected-(U$17-RST-PadRESET_ICSP) | — |
