# Adafruit EZ Link Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U$5 · Arduino radio serial

D0, D1 and reset reach the shield alongside 5 V, ground and the serial routing options.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5V | +5V | C4.1, IC2.5 (VCC), JP4.4, JP5.6, U2.1 (IN), U2.3 (EN) |
| RESET | /RESET | IC2.4 (O), JP4.6, SW3.B (S), SW3.B' (S1) |
| D0 | D0 | JP3.8, SW2.O1 (O) |
| D1 | D1 | JP3.7, SW2.O2 (O) |
| GND | GND | C1.2, C4.2, IC1.2 (GND), IC2.3 (GND), JP4.2, JP4.3, JP5.1, LED1.C, SW3.A (P), SW3.A' (P1), U$6.4, U1.13 (GND) and 4 more in the pin evidence |
| GND@1 | GND | C1.2, C4.2, IC1.2 (GND), IC2.3 (GND), JP4.2, JP4.3, JP5.1, LED1.C, SW3.A (P), SW3.A' (P1), U$6.4, U1.13 (GND) and 4 more in the pin evidence |
| GND@2 | GND | C1.2, C4.2, IC1.2 (GND), IC2.3 (GND), JP4.2, JP4.3, JP5.1, LED1.C, SW3.A (P), SW3.A' (P1), U$6.4, U1.13 (GND) and 4 more in the pin evidence |
| GND@3 | GND | C1.2, C4.2, IC1.2 (GND), IC2.3 (GND), JP4.2, JP4.3, JP5.1, LED1.C, SW3.A (P), SW3.A' (P1), U$6.4, U1.13 (GND) and 4 more in the pin evidence |
| D7 | N$4 | JP3.1 |
| D6 | N$5 | JP3.2 |
| D5 | N$8 | JP3.3 |
| D4 | N$9 | JP3.4 |
| D3 | N$11 | JP3.5 |
| D2 | N$12 | JP3.6 |
| VIN | N$13 | JP4.1 |
| 3V | N$14 | JP4.5 |
| IOREF | N$15 | JP4.7 |
| A3 | N$19 | JP6.3 |
| A2 | N$20 | JP6.4 |
| A1 | N$21 | JP6.5 |
| A0 | N$22 | JP6.6 |
| A4 | N$18 | JP6.2 |
| A5 | N$17 | JP6.1 |
| AREF | N$25 | U$6.3 |
| D8 | N$32 | U$6.10 |
| D9 | N$31 | U$6.9 |
| D10 | N$30 | U$6.8 |
| D11 | N$29 | U$6.7 |
| D12 | N$28 | U$6.6 |
| D13 | N$27 | U$6.5 |
| SCL | N$23 | U$6.1 |
| SDA | N$24 | U$6.2 |
| 5V_ICSP | unconnected-(U$5-5V-Pad5V_ICSP) | — |
| MISO | unconnected-(U$5-PadMISO) | — |
| MOSI | unconnected-(U$5-PadMOSI) | — |
| RESERVED | N$16 | JP4.8 |
| SCK | unconnected-(U$5-PadSCK) | — |
| RESET_ICSP | unconnected-(U$5-RST-PadRESET_ICSP) | — |

## JP1 · Serial and status

SRX and STX reach SW2 alongside DSR_5V and STATE.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +3V3 | C1.1, IC1.5 (VCC), R1.1, R3.2, R4.2, R6.1, R8.2, R10.2, SW1.1 (P), SW1.3 (P1), U1.12 (3.3V), U2.5 (OUT) |
| 5 | DSR_5V | IC1.1 (1A), R3.1 |
| 4 | SRX | SW2.S2 (S) |
| 1 | STATE | U1.10 (AIO_1) |
| 3 | STX | SW2.S1 (S) |

## JP5 · SPI and control

SPI_CLK, CS and both data signals reach the radio.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | +5V | C4.1, IC2.5 (VCC), JP4.4, U$5.5V, U2.1 (IN), U2.3 (EN) |
| 1 | GND | C1.2, C4.2, IC1.2 (GND), IC2.3 (GND), JP4.2, JP4.3, LED1.C, SW3.A (P), SW3.A' (P1), U$5.GND, U$5.GND@1 (GND), U$5.GND@2 (GND) and 7 more in the pin evidence |
| 2 | SPI_CLK | U1.19 (SPI_CLK) |
| 5 | SPI_CS | U1.16 (SPI_CS) |
| 3 | SPI_MISO | U1.18 (SPI_MISO) |
| 4 | SPI_MOSI | U1.17 (SPI_MOSI) |

## U$6 · Arduino bus row

Host SCL/SDA, D8–13, AREF and ground pass through.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.2, C4.2, IC1.2 (GND), IC2.3 (GND), JP4.2, JP4.3, JP5.1, LED1.C, SW3.A (P), SW3.A' (P1), U$5.GND, U$5.GND@1 (GND) and 7 more in the pin evidence |
| 3 | N$25 | U$5.AREF |
| 10 | N$32 | U$5.D8 |
| 9 | N$31 | U$5.D9 |
| 8 | N$30 | U$5.D10 |
| 7 | N$29 | U$5.D11 |
| 6 | N$28 | U$5.D12 |
| 5 | N$27 | U$5.D13 |
| 1 | N$23 | U$5.SCL |
| 2 | N$24 | U$5.SDA |

## JP6 · Host breakout

A0–5 reach the host. Check the shared pin labels before bus use.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | N$19 | U$5.A3 |
| 4 | N$20 | U$5.A2 |
| 5 | N$21 | U$5.A1 |
| 6 | N$22 | U$5.A0 |
| 2 | N$18 | U$5.A4 (A4/SDA) |
| 1 | N$17 | U$5.A5 (A5/SCL) |

## JP3 · Serial routing

D0 and D1 reach SW2 alongside host digital pins.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | D0 | SW2.O1 (O), U$5.D0 |
| 7 | D1 | SW2.O2 (O), U$5.D1 |
| 1 | N$4 | U$5.D7 |
| 2 | N$5 | U$5.D6 |
| 3 | N$8 | U$5.D5 |
| 4 | N$9 | U$5.D4 |
| 5 | N$11 | U$5.D3 |
| 6 | N$12 | U$5.D2 |

## JP4 · Power and control

Host supply and reset contacts.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | +5V | C4.1, IC2.5 (VCC), JP5.6, U$5.5V, U2.1 (IN), U2.3 (EN) |
| 6 | /RESET | IC2.4 (O), SW3.B (S), SW3.B' (S1), U$5.RESET (/RESET) |
| 2 | GND | C1.2, C4.2, IC1.2 (GND), IC2.3 (GND), JP5.1, LED1.C, SW3.A (P), SW3.A' (P1), U$5.GND, U$5.GND@1 (GND), U$5.GND@2 (GND), U$5.GND@3 (GND) and 6 more in the pin evidence |
| 3 | GND | C1.2, C4.2, IC1.2 (GND), IC2.3 (GND), JP5.1, LED1.C, SW3.A (P), SW3.A' (P1), U$5.GND, U$5.GND@1 (GND), U$5.GND@2 (GND), U$5.GND@3 (GND) and 6 more in the pin evidence |
| 1 | N$13 | U$5.VIN |
| 5 | N$14 | U$5.3V |
| 7 | N$15 | U$5.IOREF |
| 8 | N$16 | U$5.RESERVED |
