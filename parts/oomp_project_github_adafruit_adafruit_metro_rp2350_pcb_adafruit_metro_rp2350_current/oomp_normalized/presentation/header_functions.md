# Adafruit Metro RP2350 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## IOH0 · Upper digital I/O

SCL and SDA share the row with D8, D9, D10, D11, D22, D23 and ground.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C2.1, C3.2, C6.2, C10.1, C11.1, C12.1, C13.1, C17.1, C18.1, C19.1, C20.1, C21.1 and 34 more in the pin evidence |
| 10 | D8 | X4.6 (XIP_CS1/MISO1/TX1/SDA0/PWM4A/GPIO8) |
| 9 | D9 | X4.7 (CS1/RX1/SCL0/PWM4B/GPIO9) |
| 8 | D10 | X4.8 (SCK1/CTS1/SDA1/PWM5A/GPIO10) |
| 7 | D11 | X4.9 (MOSI1/RTS1/SCL1/PWM5B/GPIO11) |
| 6 | D22 | X4.22 (SCK0/CTS1/SDA1/PWM3A/GPIO22) |
| 5 | D23 | R11.1, X4.23 (MOSI0/RTS1/SCL1/PWM3B/GPIO23) |
| 4 | GND | C1.2, C2.2, C3.1, C4.2, C5.1, C6.1, C7.2, C8.1, C9.1, C10.2, C11.2, C12.2 and 72 more in the pin evidence |
| 1 | SCL | CN1.20, CONN1.4 (SCL), R13.2, X4.21 (CS0/RX1/SCL0/PWM2B/GPIO21) |
| 2 | SDA | CN1.21, CONN1.3 (SDA), R10.2, X4.20 (MISO0/TX1/SDA0/PWM2A/GPIO20) |

## AD0 · Analog inputs

Six analog-labelled contacts from the controller, numbered 0 to 5.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | X4.52 (GPIO41/ADC1/CS1/TX1/SCL0/PWM8B) |
| 2 | A1 | X4.53 (GPIO42/ADC2/SCK1/CTS1/SDA1/PWM9A) |
| 3 | A2 | X4.54 (GPIO43/ADC3/MOSI1/RTS1/SCL1/PWM9B) |
| 4 | A3 | X4.55 (GPIO44/ADC4/MISO1/TX0/SDA0/PWM10A) |
| 5 | A4 | X4.56 (GPIO45/ADC5/CS1/RX0/SCL0/PWM10B) |
| 6 | A5 | X4.57 (GPIO46/ADC6/SCK1/CTS0/SDA1/PWM11A) |

## IOL0 · Lower digital I/O

SW4 swaps RXD and TXD between D0 and D1. D2 to D7 reach the controller directly.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | D2 | X4.79 (SCK0/CTS0/SDA1/PWM1A/GPIO2) |
| 5 | D3 | X4.80 (MOSI0/RTS0/SCL1/PWM1B/GPIO3) |
| 4 | D4 | X4.1 (MISO0/TX1/SDA0/PWM2A/GPIO4) |
| 3 | D5 | X4.2 (CS0/RX1/SCL0/PWM2B/GPIO5) |
| 2 | D6 | X4.3 (SCK0/CTS1/SDA1/PWM3A/GPIO6) |
| 1 | D7 | X4.4 (MOSI0/RTS1/SCL1/PWM3B/GPIO7) |
| 8 | RXD | SW4.P1 |
| 7 | TXD | SW4.P2 |

## POWER0 · Shield rails

VIN, 3.3V, ground and reset run to the shield. The +5V contact is separate from VIN.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | +5V | C9.2, C32.2, D2.C, ICSP0.2, L2.P$2 (2), PC4.+, R1.1, R9.1, T1.2 (S), U2.1 (IN), U2.3 (ON/~{OFF}) |
| 2 | 3.3V | C2.1, C3.2, C6.2, C10.1, C11.1, C12.1, C13.1, C17.1, C18.1, C19.1, C20.1, C21.1 and 33 more in the pin evidence |
| 4 | 3.3V | C2.1, C3.2, C6.2, C10.1, C11.1, C12.1, C13.1, C17.1, C18.1, C19.1, C20.1, C21.1 and 33 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.1, C4.2, C5.1, C6.1, C7.2, C8.1, C9.1, C10.2, C11.2, C12.2 and 71 more in the pin evidence |
| 7 | GND | C1.2, C2.2, C3.1, C4.2, C5.1, C6.1, C7.2, C8.1, C9.1, C10.2, C11.2, C12.2 and 71 more in the pin evidence |
| 8 | VIN | C29.1, C31.2, IC1.3 (VIN), IC1.5 (EN), PC3.+, T2.3 (D) |
| 1 | unconnected-(POWER0-Pad1) | — |
| 3 | ~{RESET} | ICSP0.5, R21.2, SW2.2 (S), X4.35 (/RUN) |

## ICSP0 · Shield SPI

MISO, MOSI, SCK and reset are exposed on the ICSP footprint.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C9.2, C32.2, D2.C, L2.P$2 (2), PC4.+, POWER0.5, R1.1, R9.1, T1.2 (S), U2.1 (IN), U2.3 (ON/~{OFF}) |
| 6 | GND | C1.2, C2.2, C3.1, C4.2, C5.1, C6.1, C7.2, C8.1, C9.1, C10.2, C11.2, C12.2 and 72 more in the pin evidence |
| 1 | MISO | X4.36 (MISO1/TX0/SDA0/PWM6A/GPIO28) |
| 4 | MOSI | X4.39 (MOSI1/RTS0/SCL1/PWM7B/GPIO31) |
| 3 | SCK | X4.38 (SCK1/CTS0/SDA1/PWM7A/GPIO30) |
| 5 | ~{RESET} | POWER0.3, R21.2, SW2.2 (S), X4.35 (/RUN) |

## JP1 · Switch control

Switch contact shared with the T2 gate in the VIN path.

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | PWR_SWITCH | R7.1, SW1.B (P), T2.1 (G) |

## JP2 · USB host

USBH_D+ and USBH_D- reach X4. T1 and PTC1 supply the power contact.

[Highlight B40](functional_blocks.html#B40) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.2, C2.2, C3.1, C4.2, C5.1, C6.1, C7.2, C8.1, C9.1, C10.2, C11.2, C12.2 and 72 more in the pin evidence |
| 1 | Net-(JP2-Pad1) | PTC1.1 |
| 3 | USBH_D+ | R15.2, X4.40 (GPIO32/MISO0/TX0/SDA0/PWM8A) |
| 2 | USBH_D- | R14.2, X4.42 (GPIO33/CS0/RX0/SCL0/PWM8B) |
