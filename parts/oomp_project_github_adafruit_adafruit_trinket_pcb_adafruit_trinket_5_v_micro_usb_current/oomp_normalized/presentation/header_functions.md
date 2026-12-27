# Adafruit Trinket 5 V micro USB · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## CN3 · Control and status

Use the control or status pins · Exposes B3, B4, GND, RESET · connects to U1 ATtiny85-MU / Q1 reset

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | B3 | R1.2, U1.2 ((XTAL1/CLKI/OC1B/ADC3/PCINT3)PB3) |
| 3 | B4 | R2.2, U1.5 ((XTAL2/CLK0/OC1B/ADC2/PCINT4)PB4) |
| 4 | GND | B1.C, BAT0.1, BAT0.NC1 (P$1), BAT0.NC2 (P$1), C1.2, C8.2, CN1.BASE@1 (GND), CN1.BASE@2 (GND), CN1.GND, CN1.SPRT@1 (GND), CN1.SPRT@2 (GND), CN1.SPRT@3 (GND) and 9 more in the pin evidence |
| 1 | RESET | Q1.A (P), Q1.A' (P1), U1.1 ((RESET/DW/ADC0/PCINT5)PB5) |

## CN4 · ATtiny85 I/O and supply

Access B0, B1 and B2 alongside the logic supply. Check this variant for the rail voltage.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +5V | C8.1, D2.C, IC2.5 (VOUT), R3.2, R4.2, U1.15 (VCC) |
| 4 | B0 | U1.11 ((MOSI/DI/SDA/AIN0/OC0A/OC1A/AREF/PCINT0)PB0) |
| 3 | B1 | R5.2, U1.12 ((MISO/DO/AIN1/OC0B/OC1A/PCINT1)PB1) |
| 2 | B2 | U1.14 ((SCK/USCK/SCL/ADC1/T0/INT0/PCINT2)PB2) |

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
