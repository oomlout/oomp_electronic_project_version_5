# Adafruit CAP1188 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Touch electrodes

CS1–8 reach U1. WAKE/MOSI, CS, RESET and ADDR select or control operation.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C3.1, R1.5 (2), R1.6 (2), R1.7 (2), R1.8 (2), R2.5 (2), R2.6 (2), R2.7 (2), R2.8 (2), R9.2, R10.2, R11.2 and 2 more in the pin evidence |
| 13 | ADDR | R13.2, U1.14 (ADDR_COMM) |
| 2 | CS | U1.1 (SPI_CS) |
| 5 | CS1 | U1.22 (CS1) |
| 6 | CS2 | U1.21 (CS2) |
| 7 | CS3 | U1.20 (CS3) |
| 8 | CS4 | U1.19 (CS4) |
| 9 | CS5 | U1.18 (CS5) |
| 10 | CS6 | U1.17 (CS6) |
| 11 | CS7 | U1.16 (CS7) |
| 12 | CS8 | U1.15 (CS8) |
| 3 | RESET | R12.2, U1.24 (RESET) |
| 1 | WAKE/MOSI | U1.2 (WAKE/SPI_MOSI) |

## JP4 · Bus and LED lines

SCK and SDA/MISO share U1 with IRQ and LED1–8. SPI also needs JP3. Verify mode.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C2.2, C3.2, R12.1, R13.1, U1.THERM (THERMAL/GND), U2.2 (GND) |
| 13 | IRQ | R11.1, U1.13 (ALERT#/BC_IRQ#) |
| 5 | LED1 | LED1.C, U1.5 (LED1) |
| 6 | LED2 | LED2.C, U1.6 (LED2) |
| 7 | LED3 | LED3.C, U1.7 (LED3) |
| 8 | LED4 | LED4.C, U1.8 (LED4) |
| 9 | LED5 | LED5.C, U1.9 (LED5) |
| 10 | LED6 | LED6.C, U1.10 (LED6) |
| 11 | LED7 | LED7.C, U1.11 (LED7) |
| 12 | LED8 | LED8.C, U1.12 (LED8) |
| 2 | SCK | R10.1, U1.4 (SMCLK/BC_CLK/SPI_CLK) |
| 1 | SDA/MISO | R9.1, U1.3 (SMDATA/BC_DATA/SPI_MISO) |
| 3 | VIN | C2.1, U2.1 (IN), U2.3 (EN) |
