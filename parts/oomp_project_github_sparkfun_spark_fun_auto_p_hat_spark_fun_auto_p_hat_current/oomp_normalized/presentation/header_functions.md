# Spark Fun Auto p HAT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J17 · Encoder reset

ENC_RST joins U4 and the J18 programming pads.

[Highlight B81](functional_blocks.html#B81) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | !ENC_RST | J18.5, R22.1, U4.4 ((~{RESET})11) |

## J21 · IMU sync

FSYNC_3.3V reaches Q27 for translation to U7 FSYNC_1.8V.

[Highlight B82](functional_blocks.html#B82) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | !FSYNC_3.3V | Q27.3 (D), R54.1 |

## J22 · Motor reset

MTR_RST joins U6 and J23.

[Highlight B83](functional_blocks.html#B83) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | !MTR_RST | C23.1, J23.10 (~{RESET}), U6.30 (XRES) |

## J6 · Encoder IRQ

ENC_INT joins U4 and the Pi header.

[Highlight B84](functional_blocks.html#B84) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | !ENC_INT | J2.7 (GP4), J2.7B (GP4), R33.1, U4.13 ((A0)0) |

## J10 · Servo 3

CH3 reaches U1 alongside SERVO and ground. Verify the servo supply.

[Highlight B85](functional_blocks.html#B85) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | CH3 | TP3.P$1 (1), U1.9 (CH3) |
| 1 | GND | C3.2, C5.-, C6.2, C7.2, C8.2, C10.2, J2.14 (GND), J2.14B (GND), J2.20 (GND), J2.20B (GND), J2.25 (GND), J2.25B (GND) and 77 more in the pin evidence |
| 2 | SERVO | C5.+, C6.1, J3.2, J4.2, J5.2, J7.2, Q5.2 (S), Q6.4 (E) |

## J3 · Servo 0

CH0 reaches U1 alongside SERVO and ground. Verify the servo supply.

[Highlight B86](functional_blocks.html#B86) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | CH0 | TP0.P$1 (1), U1.6 (CH0) |
| 1 | GND | C3.2, C5.-, C6.2, C7.2, C8.2, C10.2, J2.14 (GND), J2.14B (GND), J2.20 (GND), J2.20B (GND), J2.25 (GND), J2.25B (GND) and 77 more in the pin evidence |
| 2 | SERVO | C5.+, C6.1, J4.2, J5.2, J7.2, J10.2, Q5.2 (S), Q6.4 (E) |

## J4 · Servo 1

CH1 reaches U1 alongside SERVO and ground. Verify the servo supply.

[Highlight B87](functional_blocks.html#B87) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | CH1 | TP1.P$1 (1), U1.7 (CH1) |
| 1 | GND | C3.2, C5.-, C6.2, C7.2, C8.2, C10.2, J2.14 (GND), J2.14B (GND), J2.20 (GND), J2.20B (GND), J2.25 (GND), J2.25B (GND) and 77 more in the pin evidence |
| 2 | SERVO | C5.+, C6.1, J3.2, J5.2, J7.2, J10.2, Q5.2 (S), Q6.4 (E) |

## J5 · Servo 2

CH2 reaches U1 alongside SERVO and ground. Verify the servo supply.

[Highlight B88](functional_blocks.html#B88) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | CH2 | TP2.P$1 (1), U1.8 (CH2) |
| 1 | GND | C3.2, C5.-, C6.2, C7.2, C8.2, C10.2, J2.14 (GND), J2.14B (GND), J2.20 (GND), J2.20B (GND), J2.25 (GND), J2.25B (GND) and 77 more in the pin evidence |
| 2 | SERVO | C5.+, C6.1, J3.2, J4.2, J7.2, J10.2, Q5.2 (S), Q6.4 (E) |

## J8 · Logic supply

5V and ground join the PCA9685 supply path.

[Highlight B89](functional_blocks.html#B89) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | C8.1, F2.2, JP2.2, Q5.3 (D), Q6.1 (E), Q7.3 (D), Q8.1 (E), Q9.3 (D), Q10.1 (E), R1.2, R2.2, R17.2 and 3 more in the pin evidence |
| 1 | GND | C3.2, C5.-, C6.2, C7.2, C8.2, C10.2, J2.14 (GND), J2.14B (GND), J2.20 (GND), J2.20B (GND), J2.25 (GND), J2.25B (GND) and 77 more in the pin evidence |

## J11 · Motor power

VIN-MTR and ground provide the external motor rail. Check source selection.

[Highlight B90](functional_blocks.html#B90) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C3.2, C5.-, C6.2, C7.2, C8.2, C10.2, J2.14 (GND), J2.14B (GND), J2.20 (GND), J2.20B (GND), J2.25 (GND), J2.25B (GND) and 77 more in the pin evidence |
| 2 | VIN-MTR | Q7.2 (S), Q8.4 (E), C24.1, C25.1, U5.1 (VM) |

## J7 · Servo power

SERVO and ground repeat the rail at J3 through J5 and J10.

[Highlight B91](functional_blocks.html#B91) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C3.2, C5.-, C6.2, C7.2, C8.2, C10.2, J2.14 (GND), J2.14B (GND), J2.20 (GND), J2.20B (GND), J2.25 (GND), J2.25B (GND) and 77 more in the pin evidence |
| 2 | SERVO | C5.+, C6.1, J3.2, J4.2, J5.2, J10.2, Q5.2 (S), Q6.4 (E) |

## J2 · Pi robotics host

SDA and SCL reach U4 and U6 with encoder and IMU interrupts. PI serial and SPI labels alone leave device paths uncertain.

[Highlight B92](functional_blocks.html#B92) · Physical role `connector/header/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C3.1, C7.1, J12.P2 (2), J15.P1 (1), J19.2, TP19.P$1 (1), J23.1 (VCC), R3.2, R12.2, R25.2, R26.2, U5.12 (VCC) and 17 more in the pin evidence |
| 17 | 3.3V | C3.1, C7.1, J12.P2 (2), J15.P1 (1), J19.2, TP19.P$1 (1), J23.1 (VCC), R3.2, R12.2, R25.2, R26.2, U5.12 (VCC) and 17 more in the pin evidence |
| 17B | 3.3V | C3.1, C7.1, J12.P2 (2), J15.P1 (1), J19.2, TP19.P$1 (1), J23.1 (VCC), R3.2, R12.2, R25.2, R26.2, U5.12 (VCC) and 17 more in the pin evidence |
| 1B | 3.3V | C3.1, C7.1, J12.P2 (2), J15.P1 (1), J19.2, TP19.P$1 (1), J23.1 (VCC), R3.2, R12.2, R25.2, R26.2, U5.12 (VCC) and 17 more in the pin evidence |
| 24 | CE0 | — |
| 24B | CE0 | — |
| 14 | GND | C3.2, C5.-, C6.2, C7.2, C8.2, C10.2, J3.1, J4.1, J5.1, J7.1, J8.1, J9.P1 (1) and 62 more in the pin evidence |
| 14B | GND | C3.2, C5.-, C6.2, C7.2, C8.2, C10.2, J3.1, J4.1, J5.1, J7.1, J8.1, J9.P1 (1) and 62 more in the pin evidence |
| 20 | GND | C3.2, C5.-, C6.2, C7.2, C8.2, C10.2, J3.1, J4.1, J5.1, J7.1, J8.1, J9.P1 (1) and 62 more in the pin evidence |
| 20B | GND | C3.2, C5.-, C6.2, C7.2, C8.2, C10.2, J3.1, J4.1, J5.1, J7.1, J8.1, J9.P1 (1) and 62 more in the pin evidence |
| 25 | GND | C3.2, C5.-, C6.2, C7.2, C8.2, C10.2, J3.1, J4.1, J5.1, J7.1, J8.1, J9.P1 (1) and 62 more in the pin evidence |
| 25B | GND | C3.2, C5.-, C6.2, C7.2, C8.2, C10.2, J3.1, J4.1, J5.1, J7.1, J8.1, J9.P1 (1) and 62 more in the pin evidence |
| 30 | GND | C3.2, C5.-, C6.2, C7.2, C8.2, C10.2, J3.1, J4.1, J5.1, J7.1, J8.1, J9.P1 (1) and 62 more in the pin evidence |
| 30B | GND | C3.2, C5.-, C6.2, C7.2, C8.2, C10.2, J3.1, J4.1, J5.1, J7.1, J8.1, J9.P1 (1) and 62 more in the pin evidence |
| 34 | GND | C3.2, C5.-, C6.2, C7.2, C8.2, C10.2, J3.1, J4.1, J5.1, J7.1, J8.1, J9.P1 (1) and 62 more in the pin evidence |
| 34B | GND | C3.2, C5.-, C6.2, C7.2, C8.2, C10.2, J3.1, J4.1, J5.1, J7.1, J8.1, J9.P1 (1) and 62 more in the pin evidence |
| 39 | GND | C3.2, C5.-, C6.2, C7.2, C8.2, C10.2, J3.1, J4.1, J5.1, J7.1, J8.1, J9.P1 (1) and 62 more in the pin evidence |
| 39B | GND | C3.2, C5.-, C6.2, C7.2, C8.2, C10.2, J3.1, J4.1, J5.1, J7.1, J8.1, J9.P1 (1) and 62 more in the pin evidence |
| 6 | GND | C3.2, C5.-, C6.2, C7.2, C8.2, C10.2, J3.1, J4.1, J5.1, J7.1, J8.1, J9.P1 (1) and 62 more in the pin evidence |
| 6B | GND | C3.2, C5.-, C6.2, C7.2, C8.2, C10.2, J3.1, J4.1, J5.1, J7.1, J8.1, J9.P1 (1) and 62 more in the pin evidence |
| 9 | GND | C3.2, C5.-, C6.2, C7.2, C8.2, C10.2, J3.1, J4.1, J5.1, J7.1, J8.1, J9.P1 (1) and 62 more in the pin evidence |
| 9B | GND | C3.2, C5.-, C6.2, C7.2, C8.2, C10.2, J3.1, J4.1, J5.1, J7.1, J8.1, J9.P1 (1) and 62 more in the pin evidence |
| 29 | GP5 | — |
| 29B | GP5 | — |
| 31 | GP6 | — |
| 31B | GP6 | — |
| 32 | GP12 | — |
| 32B | GP12 | — |
| 33 | GP13 | — |
| 33B | GP13 | — |
| 36 | GP16 | — |
| 36B | GP16 | — |
| 11 | GP17 | — |
| 11B | GP17 | — |
| 12 | GP18 | — |
| 12B | GP18 | — |
| 35 | GP19 | — |
| 35B | GP19 | — |
| 38 | GP20 | — |
| 38B | GP20 | — |
| 40 | GP21 | — |
| 40B | GP21 | — |
| 15 | GP22 | — |
| 15B | GP22 | — |
| 16 | GP23 | — |
| 16B | GP23 | — |
| 18 | GP24 | — |
| 18B | GP24 | — |
| 22 | GP25 | — |
| 22B | GP25 | — |
| 37 | GP26 | — |
| 37B | GP26 | — |
| 13 | GP27 | — |
| 13B | GP27 | — |
| 28 | ID_SC | — |
| 28B | ID_SC | — |
| 27 | ID_SD | — |
| 27B | ID_SD | — |
| 26 | IMU_INT_3.3V | TP10.P$1 (1), Q28.3 (D), R56.1 |
| 26B | IMU_INT_3.3V | TP10.P$1 (1), Q28.3 (D), R56.1 |
| 2 | N$20 | JP4.2 |
| 2B | N$20 | JP4.2 |
| 4 | N$20 | JP4.2 |
| 4B | N$20 | JP4.2 |
| 21 | PI_MISO | — |
| 21B | PI_MISO | — |
| 19 | PI_MOSI | — |
| 19B | PI_MOSI | — |
| 10 | PI_RXI | — |
| 10B | PI_RXI | — |
| 8 | PI_TXO | — |
| 8B | PI_TXO | — |
| 23 | SCLK | — |
| 23B | SCLK | — |
| 5 | SCL_3.3V | J19.4, TP4.P$1 (1), U6.26 (P0.4), J18.3, Q1.2 (S), Q23.3 (D), R4.1, U4.9 ((SCL/SCK/A4)4) |
| 5B | SCL_3.3V | J19.4, TP4.P$1 (1), U6.26 (P0.4), J18.3, Q1.2 (S), Q23.3 (D), R4.1, U4.9 ((SCL/SCK/A4)4) |
| 3 | SDA_3.3V | J19.3, TP5.P$1 (1), U6.27 (P0.5), J18.4, Q4.2 (S), Q24.3 (D), R5.1, U4.7 ((RX/SDA/MOSI/A6)~{6}) |
| 3B | SDA_3.3V | J19.3, TP5.P$1 (1), U6.27 (P0.5), J18.4, Q4.2 (S), Q24.3 (D), R5.1, U4.7 ((RX/SDA/MOSI/A6)~{6}) |
| 7 | !ENC_INT | J6.1, R33.1, U4.13 ((A0)0) |
| 7B | !ENC_INT | J6.1, R33.1, U4.13 ((A0)0) |

## J23 · SWD debug

The source identifies P3.2 as SWD data and P3.3 as clock at U6. Check MTR_RST and 3.3V.

[Highlight B93](functional_blocks.html#B93) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C3.1, C7.1, J2.1 (3.3V), J2.17 (3.3V), J2.17B (3.3V), J2.1B (3.3V), J12.P2 (2), J15.P1 (1), J19.2, TP19.P$1 (1), R3.2, R12.2 and 20 more in the pin evidence |
| 3 | GND | C3.2, C5.-, C6.2, C7.2, C8.2, C10.2, J2.14 (GND), J2.14B (GND), J2.20 (GND), J2.20B (GND), J2.25 (GND), J2.25B (GND) and 74 more in the pin evidence |
| 5 | GND | C3.2, C5.-, C6.2, C7.2, C8.2, C10.2, J2.14 (GND), J2.14B (GND), J2.20 (GND), J2.20B (GND), J2.25 (GND), J2.25B (GND) and 74 more in the pin evidence |
| 7 | GND | C3.2, C5.-, C6.2, C7.2, C8.2, C10.2, J2.14 (GND), J2.14B (GND), J2.20 (GND), J2.20B (GND), J2.25 (GND), J2.25B (GND) and 74 more in the pin evidence |
| 9 | GND | C3.2, C5.-, C6.2, C7.2, C8.2, C10.2, J2.14 (GND), J2.14B (GND), J2.20 (GND), J2.20B (GND), J2.25 (GND), J2.25B (GND) and 74 more in the pin evidence |
| 2 | P3.2 | TP7.P$1 (1), U6.12 (P3.2) |
| 4 | P3.3 | TP8.P$1 (1), U6.13 (P3.3) |
| 8 | unconnected-(J23-NC/TDI-Pad8) | — |
| 6 | unconnected-(J23-SWO/TDO-Pad6) | — |
| 10 | !MTR_RST | C23.1, J22.1, U6.30 (XRES) |
