# Adafruit Trinket 5 V · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## CN3 · Control and status

Use the control or status pins · Exposes B3, B4, GND, RESET · connects to IC3 ATTINY85-20S / Q1 reset

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | B3 | IC3.2 ((XTAL1/CLKI/OC1B/ADC3/PCINT3)PB3), R1.2 |
| 3 | B4 | IC3.3 ((XTAL2/CLKO/OC1B/ADC2/PCINT4)PB4), R2.2 |
| 4 | GND | B1.C, BAT0.1, C1.2, C8.2, CN1.GND, CN1.GND1 (GND), CN1.GND2 (GND), CN1.GND3 (GND), CN1.GND4 (GND), D1.A, D3.A, IC2.2 (GND) and 4 more in the pin evidence |
| 1 | RESET | IC3.1 ((RESET/DW/ADC0/PCINT5)PB5), Q1.A (P), Q1.A' (P1) |

## CN4 · ATtiny85 I/O and supply

Access B0, B1 and B2 alongside the logic supply. Check this variant for the rail voltage.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +5V | C8.1, D2.C, IC2.5 (VOUT), IC3.8 (VCC), R3.2, R4.2 |
| 4 | B0 | IC3.5 ((MOSI/DI/SDA/AIN0/OC0A/OC1A/AREF/PCINT0)PB0) |
| 3 | B1 | IC3.6 ((MISO/DO/AIN1/OC0B/OC1A/PCINT1)PB1), R5.2 |
| 2 | B2 | IC3.7 ((SCK/USCK/SCL/ADC1/T0/INT0/PCINT2)PB2) |

## JP1 · Supply input

Feed the input rail · Exposes VBUS

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VBUS | CN1.VBUS, D2.A |

## JP2 · Battery access

Access the battery connections · Exposes VBAT

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VBAT | BAT0.2, C1.1, IC2.1 (VIN), IC2.3 (EN) |
