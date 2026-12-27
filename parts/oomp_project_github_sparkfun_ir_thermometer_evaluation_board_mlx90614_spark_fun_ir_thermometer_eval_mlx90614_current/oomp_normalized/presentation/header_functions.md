# Spark Fun IR Thermometer Eval MLX90614 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, PC0, PC1, PC2, PC3, SCL and more · connects to U2 ATMEGA328 / U1 MLX90614_

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C2.A (+), J1.2, LED1.A, LED2.A, R1.2, R2.2, R5.2, U1.3 (VDD), U2.18 (AVCC), U2.20 (AREF), U2.4 (VCC) and 2 more in the pin evidence |
| 2 | GND | C1.2, C2.C (-), C3.2, C4.C (-), J1.6, JP1.5, JP1.6, R3.1, S1.1, S1.2, U1.4 (VSS), U2.21 (GND) and 3 more in the pin evidence |
| 3 | PC0 | U2.23 (PC0(ADC0)) |
| 4 | PC1 | U2.24 (PC1(ADC1)) |
| 5 | PC2 | U2.25 (PC2(ADC2)) |
| 6 | PC3 | U2.26 (PC3(ADC3)) |
| 8 | SCL | R2.1, U1.1 (SCL/VZ), U2.28 (PC5(ADC5/SCL)) |
| 7 | SDA | R5.1, U1.2 (PWM/SDA), U2.27 (PC4(ADC4/SDA)) |

## JP1 · UART serial

Connect serial transmit and receive lines · Exposes DTR, GND, RX, TX, VCC · connects to U2 ATMEGA328 / C5 0.1uF

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DTR | C5.2 |
| 5 | GND | C1.2, C2.C (-), C3.2, C4.C (-), J1.6, JP2.2, R3.1, S1.1, S1.2, U1.4 (VSS), U2.21 (GND), U2.3 (GND) and 2 more in the pin evidence |
| 6 | GND | C1.2, C2.C (-), C3.2, C4.C (-), J1.6, JP2.2, R3.1, S1.1, S1.2, U1.4 (VSS), U2.21 (GND), U2.3 (GND) and 2 more in the pin evidence |
| 2 | RX | U2.31 (PD1(TXD)) |
| 3 | TX | U2.30 (PD0(RXD)) |
| 4 | VCC | C3.1, C4.A (+), U3.1 (IN), U3.3 (EN) |
