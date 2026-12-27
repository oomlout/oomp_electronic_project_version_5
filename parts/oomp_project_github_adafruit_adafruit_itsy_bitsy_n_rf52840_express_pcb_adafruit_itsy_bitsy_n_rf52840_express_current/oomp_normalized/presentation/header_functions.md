# Adafruit Itsy Bitsy n RF52840 Express · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Verify IC1 74HCT1G125 against the AHC device before relying on logic compatibility.

## JP2 · I²C access + UART serial

Exposes D5_5V, D7, D9, D10, D11, D12, D13 and more · connects to MDBT1 MDBT50 / IC1 74HCT1G125DBV

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | D5_5V | IC1.4 (O) |
| 9 | D7 | MDBT1.25 (P1.08) |
| 8 | D9 | MDBT1.23 (P0.07) |
| 7 | D10 | MDBT1.21 (P0.05/AIN3) |
| 6 | D11 | MDBT1.19 (P0.26) |
| 5 | D12 | MDBT1.27 (P0.11) |
| 4 | D13 | MDBT1.29 (P0.12) |
| 2 | GND | C1.2, C2.2, C3.1, C4.1, C5.1, C7.1, C8.1, IC1.1 (OE), IC1.3 (GND), IC2.4 (VSS), L2.4 (GND), MDBT1.1 (GND) and 17 more in the pin evidence |
| 14 | RX_D0 | MDBT1.49 (P0.25) |
| 11 | SCL | MDBT1.36 (P0.14) |
| 12 | SDA | MDBT1.38 (P0.16) |
| 13 | TX_D1 | MDBT1.48 (P0.24) |
| 1 | VBAT | D3.A |
| 3 | VBUS | D1.A, MDBT1.32 (VBUS), X1.VBUS |

## JP4 · SPI access

Access the synchronous serial bus · Exposes 3.3V, A0, A1, A2, A3, A4, A5 and more · connects to MDBT1 MDBT50 / R1 10K

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 13 | 3.3V | C3.2, C4.2, C5.2, C8.2, IC2.8 (VCC), L2.3 (VDD), MDBT1.28 (VDD), MDBT1.30 (VDDH), U2.5 (OUT) |
| 10 | A0 | MDBT1.20 (P0.04/AIN2) |
| 9 | A1 | MDBT1.14 (P0.30/AIN6) |
| 8 | A2 | MDBT1.13 (P0.28/AIN4) |
| 7 | A3 | MDBT1.12 (P0.31/AIN7) |
| 6 | A4 | MDBT1.11 (P0.02/AIN0) |
| 5 | A5 | MDBT1.9 (P0.03/AIN1) |
| 1 | D2 | MDBT1.50 (P1.02) |
| 12 | EN | R1.1, U2.3 (EN) |
| 2 | MISO | MDBT1.44 (P0.20) |
| 3 | MOSI | MDBT1.39 (P0.15) |
| 4 | SCK | MDBT1.37 (P0.13) |
| 11 | VHI | C7.2, D1.C, D3.C, IC1.5 (VCC), R1.2, U2.1 (IN) |
| 14 | ~{RESET} | MDBT1.40 (P0.18/RESET), SW1.B (S), SW1.B' (S1) |
