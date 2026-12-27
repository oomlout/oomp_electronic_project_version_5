# Adafruit Music Maker MP3 Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** U4 specifies TS2012 on an AUDIOAMP_TPA2012D2 symbol. Confirm the fitted WQFN20 variant and pinout.

## U$41 · Arduino shield

ICSP data and clock use SJ2 to SJ4. D11 to D13 use SJ5 to SJ7. Reset goes to SW2. SCL and SDA only pass through.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5V | +5V | C3.1, C11.1, C16.1, C20.1, FB3.1 (P$1), JP4.4, R12.2, SJ1.2, SJ12.2, U2.3 (EN2), U2.4 (EN1), U2.5 (VIN) and 2 more in the pin evidence |
| D8 | D8 | JP6.10 |
| D9 | D9 | JP6.9 |
| D10 | D10 | JP6.8 |
| D11 | D11 | JP6.7, SJ7.1 |
| D12 | D12 | JP6.6, SJ5.1 |
| D13 | D13 | JP6.5, SJ6.1 |
| GND | GND | C3.2, C4.2, C5.2, C6.2, C7.2, C10.1, C11.2, C16.2, C19.2, C20.2, C26.2, CN1.6 (GND) and 28 more in the pin evidence |
| GND@1 | GND | C3.2, C4.2, C5.2, C6.2, C7.2, C10.1, C11.2, C16.2, C19.2, C20.2, C26.2, CN1.6 (GND) and 28 more in the pin evidence |
| GND@2 | GND | C3.2, C4.2, C5.2, C6.2, C7.2, C10.1, C11.2, C16.2, C19.2, C20.2, C26.2, CN1.6 (GND) and 28 more in the pin evidence |
| GND@3 | GND | C3.2, C4.2, C5.2, C6.2, C7.2, C10.1, C11.2, C16.2, C19.2, C20.2, C26.2, CN1.6 (GND) and 28 more in the pin evidence |
| D7 | N$18 | JP1.1, SJ8.1 |
| D6 | N$22 | JP1.2, SJ9.1 |
| D5 | N$25 | JP1.3 |
| D4 | N$24 | JP1.4, SJ10.1 |
| D3 | N$23 | JP1.5, SJ11.1 |
| D2 | N$28 | JP1.6 |
| D1 | N$29 | JP1.7 |
| D0 | N$30 | JP1.8 |
| VIN | N$13 | JP4.1 |
| 3V | N$17 | JP4.5 |
| IOREF | N$19 | JP4.7 |
| SCL | N$3 | JP6.1 |
| SDA | N$4 | JP6.2 |
| AREF | N$7 | JP6.3 |
| A3 | N$38 | JP8.3 |
| A2 | N$39 | JP8.4 |
| A1 | N$40 | JP8.5 |
| A0 | N$41 | JP8.6 |
| MISO | N$21 | SJ2.1 |
| SCK | N$16 | SJ3.1 |
| MOSI | N$15 | SJ4.1 |
| A4 | N$37 | JP8.2 |
| A5 | N$36 | JP8.1 |
| 5V_ICSP | unconnected-(U$41-5V-Pad5V_ICSP) | — |
| RESERVED | N$20 | JP4.8 |
| RESET_ICSP | unconnected-(U$41-RST-PadRESET_ICSP) | — |
| RESET | !RESET | D2.C, JP4.6, SW2.A (P), SW2.A' (P1) |

## JP6 · Digital extension

D11 to D13 can drive the SPI path via SJ5 to SJ7. SCL and SDA are pass-through contacts only.

[Highlight B40](functional_blocks.html#B40) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | D8 | U$41.D8 |
| 9 | D9 | U$41.D9 |
| 8 | D10 | U$41.D10 |
| 7 | D11 | SJ7.1, U$41.D11 |
| 6 | D12 | SJ5.1, U$41.D12 |
| 5 | D13 | SJ6.1, U$41.D13 |
| 4 | GND | C3.2, C4.2, C5.2, C6.2, C7.2, C10.1, C11.2, C16.2, C19.2, C20.2, C26.2, CN1.6 (GND) and 31 more in the pin evidence |
| 1 | N$3 | U$41.SCL |
| 2 | N$4 | U$41.SDA |
| 3 | N$7 | U$41.AREF |

## JP3 · Request and select

DREQ comes from U1. SDCS_5V reaches CN1 through U5.

[Highlight B41](functional_blocks.html#B41) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | DREQ | SJ11.2, U1.8 (DREQ) |
| 1 | SDCS_5V | R20.2, SJ10.2, U5.14 (6A) |

## JP7 · Codec control

RX_5V feeds D1 and TX comes from U1. Select and reset use U5. SD_DETECT reaches CN1. SHUTDOWN reaches U4.

[Highlight B42](functional_blocks.html#B42) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | CS_5V | R21.1, SJ8.2, U5.5 (2A) |
| 1 | RST_5V | C26.1, D2.A, R9.1, U5.3 (1A) |
| 4 | RX_5V | D1.C |
| 5 | SD_DETECT | CN1.CD1 (CARD_DETECT) |
| 2 | SHUTDOWN | R12.1, U4.7 (SHUTDOWN_L), U4.8 (SHUTDOWN_R) |
| 3 | TX | U1.27 (TX) |
| 7 | XDCS_5V | R19.2, SJ9.2, U5.7 (3A) |

## MP3GPIO0 · Codec GPIO

GPIO1 through GPIO7 reach U1 and 100k pulls to GND. The opposite row carries 3.3V.

[Highlight B43](functional_blocks.html#B43) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C7.1, C19.1, CN1.4 (SD_VDD), FB1.1 (P$1), R9.2, R10.2, R19.1, R20.1, R21.2, U1.14 (IOVDD), U1.19 (IOVDD), U1.32 (XTEST) and 3 more in the pin evidence |
| 11 | 3.3V | C7.1, C19.1, CN1.4 (SD_VDD), FB1.1 (P$1), R9.2, R10.2, R19.1, R20.1, R21.2, U1.14 (IOVDD), U1.19 (IOVDD), U1.32 (XTEST) and 3 more in the pin evidence |
| 13 | 3.3V | C7.1, C19.1, CN1.4 (SD_VDD), FB1.1 (P$1), R9.2, R10.2, R19.1, R20.1, R21.2, U1.14 (IOVDD), U1.19 (IOVDD), U1.32 (XTEST) and 3 more in the pin evidence |
| 3 | 3.3V | C7.1, C19.1, CN1.4 (SD_VDD), FB1.1 (P$1), R9.2, R10.2, R19.1, R20.1, R21.2, U1.14 (IOVDD), U1.19 (IOVDD), U1.32 (XTEST) and 3 more in the pin evidence |
| 5 | 3.3V | C7.1, C19.1, CN1.4 (SD_VDD), FB1.1 (P$1), R9.2, R10.2, R19.1, R20.1, R21.2, U1.14 (IOVDD), U1.19 (IOVDD), U1.32 (XTEST) and 3 more in the pin evidence |
| 7 | 3.3V | C7.1, C19.1, CN1.4 (SD_VDD), FB1.1 (P$1), R9.2, R10.2, R19.1, R20.1, R21.2, U1.14 (IOVDD), U1.19 (IOVDD), U1.32 (XTEST) and 3 more in the pin evidence |
| 9 | 3.3V | C7.1, C19.1, CN1.4 (SD_VDD), FB1.1 (P$1), R9.2, R10.2, R19.1, R20.1, R21.2, U1.14 (IOVDD), U1.19 (IOVDD), U1.32 (XTEST) and 3 more in the pin evidence |
| 2 | GPIO1 | R8.1, U1.34 (GPIO1) |
| 4 | GPIO2 | R13.1, U1.9 (GPIO2/DCLK) |
| 6 | GPIO3 | R14.1, U1.10 (GPIO3/SDATA) |
| 8 | GPIO4 | R15.1, U1.36 (GPIO4/I2S_LROUT) |
| 10 | GPIO5 | R16.1, U1.25 (GPIO5/I2S_MCLK) |
| 12 | GPIO6 | R17.1, U1.11 (GPIO6/I2S_SCLK) |
| 14 | GPIO7 | R18.1, U1.12 (GPIO7/I2S_SDATA) |

## JP2 · Codec inputs

MICN, MICP and LINE2 reach U1 and shunt capacitors C23 to C25.

[Highlight B44](functional_blocks.html#B44) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | LINE2 | C25.1, U1.48 (LINE2) |
| 1 | MICN | C23.1, U1.2 (MIC_N) |
| 2 | MICP | C24.1, U1.1 (MIC_P/LINEIN) |

## JP8 · Analog extension

A0 to A5 pass through from the shield. A4/SDA and A5/SCL have no local I²C target.

[Highlight B45](functional_blocks.html#B45) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | N$38 | U$41.A3 |
| 4 | N$39 | U$41.A2 |
| 5 | N$40 | U$41.A1 |
| 6 | N$41 | U$41.A0 |
| 2 | N$37 | U$41.A4 (A4/SDA) |
| 1 | N$36 | U$41.A5 (A5/SCL) |

## JP1 · D0 to D7

SJ8 to SJ11 can link D7, D6, D4 and D3 to CS, XDCS, SDCS and DREQ.

[Highlight B46](functional_blocks.html#B46) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | N$18 | SJ8.1, U$41.D7 |
| 2 | N$22 | SJ9.1, U$41.D6 |
| 3 | N$25 | U$41.D5 |
| 4 | N$24 | SJ10.1, U$41.D4 |
| 5 | N$23 | SJ11.1, U$41.D3 |
| 6 | N$28 | U$41.D2 |
| 7 | N$29 | U$41.D1 |
| 8 | N$30 | U$41.D0 |

## JP4 · Arduino rails

Host VIN, +5V, 3V, IOREF, grounds, reset and reserved contact. U2 draws from +5V.

[Highlight B47](functional_blocks.html#B47) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | +5V | C3.1, C11.1, C16.1, C20.1, FB3.1 (P$1), R12.2, SJ1.2, SJ12.2, U$41.5V, U2.3 (EN2), U2.4 (EN1), U2.5 (VIN) and 2 more in the pin evidence |
| 2 | GND | C3.2, C4.2, C5.2, C6.2, C7.2, C10.1, C11.2, C16.2, C19.2, C20.2, C26.2, CN1.6 (GND) and 30 more in the pin evidence |
| 3 | GND | C3.2, C4.2, C5.2, C6.2, C7.2, C10.1, C11.2, C16.2, C19.2, C20.2, C26.2, CN1.6 (GND) and 30 more in the pin evidence |
| 1 | N$13 | U$41.VIN |
| 5 | N$17 | U$41.3V |
| 7 | N$19 | U$41.IOREF |
| 8 | N$20 | U$41.RESERVED |
| 6 | !RESET | D2.C, SW2.A (P), SW2.A' (P1), U$41.RESET (/RESET) |
