# TMC2209 Camera Slider PCB · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MOTOR1 · Motor module serial

Pin 2 shares RX with KB2040-1 and reaches TX via 2.2k R1. EN_1 has no peer. Pins 3–8 open.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | +3V3 | KB2040-2.9, MOTOR2.10, TFT0.11 |
| 1 | EN_1 | — |
| 9 | GND | DCJACK0.GND, DCJACK0.GNDBREAK, J1.1, J2.1, KB2040-1.10, KB2040-1.9, KB2040-2.11, MOTOR2.9, MPM3601.1, ROTARY0.P$2, ROTARY0.P$C, ROTARY0.P$GND1 and 4 more in the pin evidence |
| 2 | RX | KB2040-1.11, R1.2 |
| 3 | unconnected-(MOTOR1-Pad3) | — |
| 4 | unconnected-(MOTOR1-Pad4) | — |
| 5 | unconnected-(MOTOR1-Pad5) | — |
| 6 | unconnected-(MOTOR1-Pad6) | — |
| 7 | unconnected-(MOTOR1-Pad7) | — |
| 8 | unconnected-(MOTOR1-Pad8) | — |

## MOTOR2 · Motor module serial

Pin 2 shares RX_2 with KB2040-1 and reaches TX_2 via 2.2k R2. EN_2 has no peer. Pins 3–8 open.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | +3V3 | KB2040-2.9, MOTOR1.10, TFT0.11 |
| 1 | EN_2 | — |
| 9 | GND | DCJACK0.GND, DCJACK0.GNDBREAK, J1.1, J2.1, KB2040-1.10, KB2040-1.9, KB2040-2.11, MOTOR1.9, MPM3601.1, ROTARY0.P$2, ROTARY0.P$C, ROTARY0.P$GND1 and 4 more in the pin evidence |
| 2 | RX_2 | KB2040-1.5, R2.2 |
| 3 | unconnected-(MOTOR2-Pad3) | — |
| 4 | unconnected-(MOTOR2-Pad4) | — |
| 5 | unconnected-(MOTOR2-Pad5) | — |
| 6 | unconnected-(MOTOR2-Pad6) | — |
| 7 | unconnected-(MOTOR2-Pad7) | — |
| 8 | unconnected-(MOTOR2-Pad8) | — |

## TFT0 · TFT serial and control

MO, SCK and CS reach KB2040-2. DC and RST reach KB2040-1. LIT has no peer. Pin 11 is +3V3.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | +3V3 | KB2040-2.9, MOTOR1.10, MOTOR2.10 |
| 5 | CS | KB2040-2.1 |
| 3 | DC | KB2040-1.2 |
| 9 | GND | DCJACK0.GND, DCJACK0.GNDBREAK, J1.1, J2.1, KB2040-1.10, KB2040-1.9, KB2040-2.11, MOTOR1.9, MOTOR2.9, MPM3601.1, ROTARY0.P$2, ROTARY0.P$C and 4 more in the pin evidence |
| 1 | LIT | — |
| 6 | MO | KB2040-2.2 |
| 4 | RST | KB2040-1.1 |
| 8 | SCK | KB2040-2.4 |
| 2 | unconnected-(TFT0-Pad2) | — |
| 7 | unconnected-(TFT0-Pad7) | — |
| 10 | unconnected-(TFT0-Pad10) | — |

## KB2040-1 · Encoder and motor serial

ENC_A, ENC_B and button reach ROTARY0. Two TX/RX pairs join via R1 and R2. DC and RST reach TFT0.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | DC | TFT0.3 |
| 3 | ENC_A | ROTARY0.P$A |
| 4 | ENC_B | ROTARY0.P$B |
| 8 | ENC_BUTTON | ROTARY0.P$1 |
| 10 | GND | DCJACK0.GND, DCJACK0.GNDBREAK, J1.1, J2.1, KB2040-2.11, MOTOR1.9, MOTOR2.9, MPM3601.1, ROTARY0.P$2, ROTARY0.P$C, ROTARY0.P$GND1, ROTARY0.P$GND2 and 3 more in the pin evidence |
| 9 | GND | DCJACK0.GND, DCJACK0.GNDBREAK, J1.1, J2.1, KB2040-2.11, MOTOR1.9, MOTOR2.9, MPM3601.1, ROTARY0.P$2, ROTARY0.P$C, ROTARY0.P$GND1, ROTARY0.P$GND2 and 3 more in the pin evidence |
| 1 | RST | TFT0.4 |
| 11 | RX | MOTOR1.2, R1.2 |
| 5 | RX_2 | MOTOR2.2, R2.2 |
| 12 | TX | R1.1 |
| 6 | TX_2 | R2.1 |
| 7 | unconnected-(KB2040-1-Pad7) | — |
| 13 | unconnected-(KB2040-1-Pad13) | — |

## KB2040-2 · Display and auxiliary I/O

CS, MO and SCK reach TFT0. A2/A3 reach X2/X1. D- has no peer. +5V and +3V3 are separate.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | +3V3 | MOTOR1.10, MOTOR2.10, TFT0.11 |
| 12 | +5V | MPM3601.2 |
| 7 | A2 | X2.1 (S) |
| 8 | A3 | X1.1 (S) |
| 1 | CS | TFT0.5 |
| 13 | D- | — |
| 11 | GND | DCJACK0.GND, DCJACK0.GNDBREAK, J1.1, J2.1, KB2040-1.10, KB2040-1.9, MOTOR1.9, MOTOR2.9, MPM3601.1, ROTARY0.P$2, ROTARY0.P$C, ROTARY0.P$GND1 and 4 more in the pin evidence |
| 2 | MO | TFT0.6 |
| 4 | SCK | TFT0.8 |
| 3 | unconnected-(KB2040-2-Pad3) | — |
| 5 | unconnected-(KB2040-2-Pad5) | — |
| 6 | unconnected-(KB2040-2-Pad6) | — |
| 10 | unconnected-(KB2040-2-Pad10) | — |

## MPM3601 · Regulator module

VCC reaches the barrel and J1/J2. +5V reaches KB2040-2. MPM_EN has no peer.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | KB2040-2.12 |
| 1 | GND | DCJACK0.GND, DCJACK0.GNDBREAK, J1.1, J2.1, KB2040-1.10, KB2040-1.9, KB2040-2.11, MOTOR1.9, MOTOR2.9, ROTARY0.P$2, ROTARY0.P$C, ROTARY0.P$GND1 and 4 more in the pin evidence |
| 4 | MPM_EN | — |
| 3 | VCC | DCJACK0.PWR, J1.2, J2.2 |
