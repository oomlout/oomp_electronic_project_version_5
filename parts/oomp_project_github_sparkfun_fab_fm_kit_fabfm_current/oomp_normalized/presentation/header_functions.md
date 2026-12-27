# fabfm · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · Amplified audio output

Connect the amplified signal through C11 and its ground return.

[Highlight B2](functional_blocks.html#B2) · Physical role `audio/amplifier/lm386`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C2.2 (-), C3.1, C4.1, C5.1, C6.2 (-), C8.1, IC2.22 (GND), IC2.8 (GND), J1.GND, J1.GNDBREAK, J2.6, JP1.CTS (5) and 11 more in the pin evidence |
| 1 | Net-(C11--) | C11.2 (-) |

## JP12 · Digital I/O

Connect external digital inputs or outputs · Exposes A0, A1, A2, A3, D9, D10, GND · connects to IC2 ATMEGA328P_PDIP_EZ_PB0

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | A0 | IC2.23 (PC0(ADC0)) |
| 4 | A1 | IC2.24 (PC1(ADC1)) |
| 3 | A2 | IC2.25 (PC2(ADC2)) |
| 2 | A3 | IC2.26 (PC3(ADC3)) |
| 7 | D9 | IC2.15 (PB1(OC1A)) |
| 6 | D10 | IC2.16 (PB2(SS/OC1B)) |
| 1 | GND | C2.2 (-), C3.1, C4.1, C5.1, C6.2 (-), C8.1, IC2.22 (GND), IC2.8 (GND), J1.GND, J1.GNDBREAK, J2.6, JP1.CTS (5) and 11 more in the pin evidence |

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, AOUT, GND, RST, SCL, SDA · connects to IC2 ATMEGA328P_PDIP_EZ_PB0 / R3 15k

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/module`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | 3.3V | C3.2, C4.2, C6.1 (+), IC2.20 (AVCC), IC2.21 (AREF), IC2.7 (VCC), J2.2, R1.P$2 (2), SJ1.1, U5.OUT |
| 10 | AOUT | R3.P$1 (1) |
| 9 | AOUT | R3.P$1 (1) |
| 8 | GND | C2.2 (-), C3.1, C4.1, C5.1, C6.2 (-), C8.1, IC2.22 (GND), IC2.8 (GND), J1.GND, J1.GNDBREAK, J2.6, JP1.CTS (5) and 11 more in the pin evidence |
| 3 | RST | IC2.6 (PD4(XCK/T0)) |
| 5 | SCL | IC2.28 (PC5(ADC5/SCL)) |
| 6 | SDA | IC2.27 (PC4(ADC4/SDA)) |
| 1 | unconnected-(JP2-Pad1) | — |
| 2 | unconnected-(JP2-Pad2) | — |
| 4 | unconnected-(JP2-Pad4) | — |

## JP3 · Power rails

Exposes GND, RAW

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/power`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C2.2 (-), C3.1, C4.1, C5.1, C6.2 (-), C8.1, IC2.22 (GND), IC2.8 (GND), J1.GND, J1.GNDBREAK, J2.6, JP1.CTS (5) and 11 more in the pin evidence |
| 2 | RAW | J1.PWR, U3.S1 (1) |
