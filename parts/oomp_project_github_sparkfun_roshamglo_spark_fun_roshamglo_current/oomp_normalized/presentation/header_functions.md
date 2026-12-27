# Spark Fun Roshamglo · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · Joystick and IR pins

GPIO 0 to 2 reach the joystick. GPIO 3 reaches the IR receiver link. VIN and 3.3V are also exposed.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 0 | IC1.5 ((PCINT0/AREF/ADC0)PA0), S1.D (DOWN) |
| 2 | 1 | IC1.4 ((PCINT1/AIN0/ADC1)PA1), S1.B (RIGHT) |
| 3 | 2 | IC1.3 ((PCINT2/AIN1/ADC2)PA2), S1.A (UP) |
| 4 | 3 | IC1.2 ((PCINT3/T0/ADC3)PA3), JP4.2 |
| 5 | 3.3V | C1.1, C6.1, IC1.9 (VCC), J1.2, JP5.1, R6.2, R8.2, U1.2 (VS), U3.5 (OUT) |
| 6 | VIN | C5.1, D4.C, J2.5V (VBUS), R3.2, U3.1 (IN), U3.3 (EN) |

## J5 · Control and status

Use the control or status pins · Exposes 4, 5, 6, 7, 8, GND, ~{RESET} · connects to IC1 ATTINY84A / S1 JOYSTICK_MINI

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 4 | IC1.1 ((PCINT4/T1/SCL/USCK/ADC4)PA4), S1.C (LEFT) |
| 3 | 5 | IC1.20 ((PCINT5/OC1B/MISO/DO/ADC5)PA5), JP3.2 |
| 4 | 6 | IC1.16 ((PCINT6/OC1A/SDA/MOSI/ADC6)PA6), S1.CTR (CENT) |
| 5 | 7 | IC1.15 ((PCINT7/ICP/OC0B/ADC7)PA7), JP2.2 |
| 6 | 8 | IC1.14 ((PCINT10/INT0/OC0A/CKOUT)PB2), JP1.2 |
| 1 | GND | BT3.GND@1 (-), C1.2, C5.2, C6.2, D3.P$3 (GC), D3.P$4 (RC), D5.C, IC1.8 (GND), J2.GND, Q1.2 (E), S1.GND, S3.3 (2) and 4 more in the pin evidence |
| 7 | ~{RESET} | IC1.13 ((PCINT11/~{RESET/DW})PB3), R8.1, S3.1, S3.2 (1) |

## J1 · IR LED resistor contacts

The two contacts span R6 from 3.3V to the D6 anode.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C6.1, IC1.9 (VCC), J3.5, JP5.1, R6.2, R8.2, U1.2 (VS), U3.5 (OUT) |
| 1 | Net-(D6-A) | D6.2 (A), R6.1 |
