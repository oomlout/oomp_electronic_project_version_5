# Spark Fun Wi Fly GSX Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · SPI access + UART serial

Exposes 3.3V-ROUT, CLK, EPC-A, EPC-B, F_AWAKE, GPIO-12, GPIO-13 and more · connects to U1 RN-131G

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 17 | 3.3V-ROUT | JP3.3, U1.P$17 (3.3V-ROUT) |
| 15 | CLK | U1.P$15 (CLK) |
| 6 | EPC-A | U1.P$6 (EPC-A) |
| 7 | EPC-B | U1.P$7 (EPC-B) |
| 9 | F_AWAKE | U1.P$9 (F_AWAKE) |
| 11 | GPIO-12 | U1.P$11 (GPIO-12) |
| 10 | GPIO-13 | U1.P$10 (GPIO-13) |
| 16 | MISO | U1.P$16 (MISO) |
| 14 | MOSI | U1.P$14 (MOSI) |
| 5 | RESET | U1.P$5 (RESET) |
| 12 | RX | U1.P$12 (RX) |
| 2 | SEN4 | U1.P$2 (SEN4) |
| 3 | SEN5 | U1.P$3 (SEN5) |
| 1 | SEN6 | U1.P$1 (SEN6) |
| 4 | SEN7 | U1.P$4 (SEN7) |
| 8 | S_CAP | U1.P$8 (S_CAP) |
| 13 | TX | U1.P$13 (TX) |

## J2 · UART serial

Connect serial transmit and receive lines · Exposes 3.3V-RIN, DMA-RX, DMA-TX, GND, GPIO-4, GPIO-5, GPIO-6 and more · connects to U1 RN-131G

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 17 | 3.3V-RIN | JP3.2, U1.P$18 (3.3V-RIN) |
| 12 | DMA-RX | U1.P$23 (DMA-RX) |
| 13 | DMA-TX | U1.P$22 (DMA-TX) |
| 16 | GND | JP3.1, R1.2, R2.2, U1.P$19 (GND), U1.P$36 (GND), U1.P$37 (GND), U1.P$38 (GND), U1.P$39 (GND), U1.P$40 (GND), U1.P$41 (GND), U1.P$42 (GND), U1.P$43 (GND) and 1 more in the pin evidence |
| 6 | GPIO-4 | LED1.A, U1.P$29 (GPIO-4) |
| 7 | GPIO-5 | U1.P$28 (GPIO-5) |
| 8 | GPIO-6 | LED2.A, U1.P$27 (GPIO-6) |
| 9 | GPIO-7 | U1.P$26 (GPIO-7) |
| 10 | GPIO-8 | U1.P$25 (GPIO-8) |
| 11 | GPIO-9 | JP2.2, U1.P$24 (GPIO-9) |
| 1 | SEN0 | U1.P$34 (SEN0) |
| 5 | SEN1 | U1.P$30 (SEN1) |
| 4 | SEN2 | U1.P$31 (SEN2) |
| 3 | SEN3 | U1.P$32 (SEN3) |
| 2 | SENSE-PWR | U1.P$33 (SENSE-PWR) |
| 15 | VDD-BATT | JP1.1, U1.P$20 (VDD-BATT) |
| 14 | VDD-IN | JP1.2, JP2.1, U1.P$21 (VDD-IN) |
