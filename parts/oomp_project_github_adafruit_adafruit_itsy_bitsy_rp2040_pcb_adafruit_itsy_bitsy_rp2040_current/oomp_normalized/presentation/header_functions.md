# Adafruit Itsy Bitsy RP2040 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Verify IC1 74HCT1G125 against the AHC device before relying on logic compatibility. The DBV value also differs from the DCK SC70-5 footprint.

## JP2 · I²C access + UART serial

Exposes D5_5V, D7, D9, D10, D11, D12, D13 and more · connects to IC3 RP2040_QFN56 / IC1 74HCT1G125DBV

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | D5_5V | IC1.4 (O) |
| 9 | D7 | IC3.8 (GPIO6) |
| 8 | D9 | IC3.9 (GPIO7) |
| 7 | D10 | IC3.11 (GPIO8) |
| 6 | D11 | IC3.12 (GPIO9) |
| 5 | D12 | IC3.13 (GPIO10) |
| 4 | D13 | IC3.14 (GPIO11), R7.1 |
| 2 | GND | C2.2, C3.1, C4.1, C6.2, C8.2, C10.2, C11.2, C12.2, C13.2, C16.2, C19.1, C20.1 and 20 more in the pin evidence |
| 14 | RX | IC3.3 (GPIO1) |
| 11 | SCL | IC3.5 (GPIO3) |
| 12 | SDA | IC3.4 (GPIO2) |
| 13 | TX | IC3.2 (GPIO0) |
| 1 | VBAT | D1.A |
| 3 | VBUS | D2.A, X3.VBUS |

## JP4 · SPI access

Access the synchronous serial bus · Exposes +3V3, A0, A1, A2, A3, D2, D24 and more · connects to IC3 RP2040_QFN56 / SW2 KMR2

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | +3V3 | C2.1, C8.1, C10.1, C12.1, C13.1, C16.1, IC3.1 (IOVDD), IC3.10 (IOVDD), IC3.22 (IOVDD), IC3.33 (IOVDD), IC3.42 (IOVDD), IC3.43 (ADC_IOVDD) and 7 more in the pin evidence |
| 13 | +3V3 | C2.1, C8.1, C10.1, C12.1, C13.1, C16.1, IC3.1 (IOVDD), IC3.10 (IOVDD), IC3.22 (IOVDD), IC3.33 (IOVDD), IC3.42 (IOVDD), IC3.43 (ADC_IOVDD) and 7 more in the pin evidence |
| 10 | A0 | IC3.38 (GPIO26/AD0) |
| 9 | A1 | IC3.39 (GPIO27/AD1) |
| 8 | A2 | IC3.40 (GPIO28/AD2) |
| 7 | A3 | IC3.41 (GPIO29/AD3) |
| 1 | D2 | IC3.15 (GPIO12) |
| 6 | D24 | IC3.36 (GPIO24) |
| 5 | D25 | IC3.37 (GPIO25) |
| 2 | MISO | IC3.31 (GPIO20) |
| 3 | MOSI | IC3.30 (GPIO19) |
| 4 | SCK | IC3.29 (GPIO18) |
| 11 | VHI | C6.1, D1.C, D2.C, IC1.5 (VCC), R1.1, U2.1 (IN) |
| 14 | ~{RESET} | IC3.26 (/RUN), R5.2, SW2.A (P), SW2.A' (P1) |

## JP1 · SWD debug

Connect a debugger to clock and data · Exposes D3, D4, EN, SWCLK, SWDIO · connects to IC3 RP2040_QFN56 / R1 10K

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | D3 | IC3.7 (GPIO5) |
| 5 | D4 | IC3.6 (GPIO4) |
| 1 | EN | R1.2, U2.3 (EN) |
| 3 | SWCLK | IC3.24 (SWCLK) |
| 2 | SWDIO | IC3.25 (SWDIO) |
