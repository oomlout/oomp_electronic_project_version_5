# Danger Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Serial cascade

U2 QH* feeds SERIAL_OUT. LATCH and CLOCK share U2 inputs. Pin 1 takes VCC.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | CLOCK | U1.D8, U2.11 (SCK) |
| 5 | GND | C1.2, C2.2, R1.P$1 (1), R2.P$1 (1), R3.P$1 (1), R6.3 (A), R7.3 (A), R8.3 (A), R30.P$1 (1), S1.1, S2.1, S3.1 and 8 more in the pin evidence |
| 2 | LATCH | U1.D7, U2.12 (RCK) |
| 4 | SERIAL_OUT | U2.9 (QH*) |
| 1 | VCC | C1.1, C2.1, LED1.A, R5.2 (P$2), R6.1 (E), R7.1 (E), R8.1 (E), U1.5V, U2.10 (SCL), U2.16 (VCC), U4.1 (VCC), U6.3 (G1) and 1 more in the pin evidence |

## U1 · Shield host

A0 to A4 read controls and sensors. D3 feeds SG1. D4, D7 and D8 feed U2. D10 to D12 take buttons.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| A0 | A0 | R8.2A (S) |
| A1 | A1 | R7.2A (S) |
| A2 | A2 | R6.2A (S) |
| A3 | A3 | R5.1 (P$1), R30.P$2 (2) |
| A4 | A4 | U4.2 (VOUT) |
| D3 | BUZZER | SG1.+ (1) |
| D8 | CLOCK | JP1.3, U2.11 (SCK) |
| D2 | D2 | R4.P$2 (2) |
| D5 | D5 | LED2.A |
| D6 | D6 | LED3.A |
| D9 | D9 | R4.P$1 (1) |
| D10 | D10 | S1.3 (2) |
| D11 | D11 | S2.3 (2) |
| D12 | D12 | S3.3 (2) |
| GND@0 | GND | C1.2, C2.2, JP1.5, R1.P$1 (1), R2.P$1 (1), R3.P$1 (1), R6.3 (A), R7.3 (A), R8.3 (A), R30.P$1 (1), S1.1, S2.1 and 6 more in the pin evidence |
| GND@1 | GND | C1.2, C2.2, JP1.5, R1.P$1 (1), R2.P$1 (1), R3.P$1 (1), R6.3 (A), R7.3 (A), R8.3 (A), R30.P$1 (1), S1.1, S2.1 and 6 more in the pin evidence |
| GND@2 | GND | C1.2, C2.2, JP1.5, R1.P$1 (1), R2.P$1 (1), R3.P$1 (1), R6.3 (A), R7.3 (A), R8.3 (A), R30.P$1 (1), S1.1, S2.1 and 6 more in the pin evidence |
| D7 | LATCH | JP1.2, U2.12 (RCK) |
| RES | Net-(S4-2) | S4.3 (2) |
| D4 | SERIAL_IN | U2.14 (SER) |
| 5V | VCC | C1.1, C2.1, JP1.1, LED1.A, R5.2 (P$2), R6.1 (E), R7.1 (E), R8.1 (E), U2.10 (SCL), U2.16 (VCC), U4.1 (VCC), U6.3 (G1) and 1 more in the pin evidence |
| 3.3V | unconnected-(U1-Pad3.3V) | — |
| A5 | unconnected-(U1-PadA5) | — |
| AREF | unconnected-(U1-PadAREF) | — |
| D13 | unconnected-(U1-PadD13) | — |
| RX | unconnected-(U1-PadRX) | — |
| TX | unconnected-(U1-PadTX) | — |
| VIN | unconnected-(U1-PadVIN) | — |
