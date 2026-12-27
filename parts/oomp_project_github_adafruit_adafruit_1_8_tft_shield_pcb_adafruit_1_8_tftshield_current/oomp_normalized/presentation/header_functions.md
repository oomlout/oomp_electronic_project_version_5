# Adafruit 1.8 TFTshield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U$2 · Arduino display and card SPI

Shared clock and data accompany independent CARDCS_5V and TFTCS_5V selects.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5V | +5V | C1.1, IC2.1 (VIN), IC2.3 (EN), POWER0.4, R9.2 |
| D4 | CARDCS_5V | DIGITALS0.4, IC1.11 (I) |
| GND | GND | BTN1.COMMON1 (1), BTN1.COMMON2 (2), C1.2, C2.2, C3.2, C4.2, DIGITALS2.2, IC1.8 (VSS), IC2.2 (GND), POWER0.2, POWER0.3, Q1.E and 8 more in the pin evidence |
| GND1 | GND | BTN1.COMMON1 (1), BTN1.COMMON2 (2), C1.2, C2.2, C3.2, C4.2, DIGITALS2.2, IC1.8 (VSS), IC2.2 (GND), POWER0.2, POWER0.3, Q1.E and 8 more in the pin evidence |
| GND2 | GND | BTN1.COMMON1 (1), BTN1.COMMON2 (2), C1.2, C2.2, C3.2, C4.2, DIGITALS2.2, IC1.8 (VSS), IC2.2 (GND), POWER0.2, POWER0.3, Q1.E and 8 more in the pin evidence |
| D12 | MISO | DIGITALS2.4, U$3.7 (DATA_OUT) |
| D11 | MOSI_5V | DIGITALS2.5, IC1.5 (I) |
| A5 | Net-(ANALOGS0-Pad1) | ANALOGS0.1 |
| A4 | Net-(ANALOGS0-Pad2) | ANALOGS0.2 |
| A3 | Net-(ANALOGS0-Pad3) | ANALOGS0.3, NAV0.1, R3.2, R4.2, R5.2, R6.2, R7.2, R8.1 |
| A2 | Net-(ANALOGS0-Pad4) | ANALOGS0.4 |
| A1 | Net-(ANALOGS0-Pad5) | ANALOGS0.5 |
| A0 | Net-(ANALOGS0-Pad6) | ANALOGS0.6 |
| D7 | Net-(DIGITALS0-Pad1) | DIGITALS0.1 |
| D6 | Net-(DIGITALS0-Pad2) | DIGITALS0.2 |
| D5 | Net-(DIGITALS0-Pad3) | DIGITALS0.3 |
| D3 | Net-(DIGITALS0-Pad5) | DIGITALS0.5 |
| D2 | Net-(DIGITALS0-Pad6) | DIGITALS0.6 |
| D1 | Net-(DIGITALS0-Pad7) | DIGITALS0.7 |
| D0 | Net-(DIGITALS0-Pad8) | DIGITALS0.8 |
| AREF | Net-(DIGITALS2-Pad1) | DIGITALS2.1 |
| D9 | Net-(DIGITALS2-Pad7) | DIGITALS2.7 |
| VIN | Net-(POWER0-Pad1) | POWER0.1 |
| 3V | Net-(POWER0-Pad5) | POWER0.5 |
| RESET | RESET_5V | IC1.9 (I), POWER0.6, U$4.B (S), U$4.B' (S1) |
| D13 | SCK_5V | DIGITALS2.3, IC1.3 (I) |
| D10 | TFTCS_5V | DIGITALS2.6, IC1.7 (I) |
| D8 | TFTDC_5V | DIGITALS2.8, IC1.14 (I) |

## BACKLITE0 · Backlight control

R9 biases the R2 path to Q1.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(BACKLITE0-Pad1) | R2.2, R9.1 |

## NAV0 · Navigation sense

NAV0 and ANALOGS0 pin 3 meet the BTN1 resistor ladder.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(ANALOGS0-Pad3) | ANALOGS0.3, R3.2, R4.2, R5.2, R6.2, R7.2, R8.1, U$2.A3 |

## ANALOGS0 · Navigation sense

NAV0 and ANALOGS0 pin 3 meet the BTN1 resistor ladder.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(ANALOGS0-Pad1) | U$2.A5 |
| 2 | Net-(ANALOGS0-Pad2) | U$2.A4 |
| 3 | Net-(ANALOGS0-Pad3) | NAV0.1, R3.2, R4.2, R5.2, R6.2, R7.2, R8.1, U$2.A3 |
| 4 | Net-(ANALOGS0-Pad4) | U$2.A2 |
| 5 | Net-(ANALOGS0-Pad5) | U$2.A1 |
| 6 | Net-(ANALOGS0-Pad6) | U$2.A0 |

## POWER0 · Host power and reset

+5V feeds IC2. RESET_5V reaches the switch and buffer.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | +5V | C1.1, IC2.1 (VIN), IC2.3 (EN), R9.2, U$2.5V |
| 2 | GND | BTN1.COMMON1 (1), BTN1.COMMON2 (2), C1.2, C2.2, C3.2, C4.2, DIGITALS2.2, IC1.8 (VSS), IC2.2 (GND), Q1.E, U$1.13 (GND2), U$1.2 (GND) and 9 more in the pin evidence |
| 3 | GND | BTN1.COMMON1 (1), BTN1.COMMON2 (2), C1.2, C2.2, C3.2, C4.2, DIGITALS2.2, IC1.8 (VSS), IC2.2 (GND), Q1.E, U$1.13 (GND2), U$1.2 (GND) and 9 more in the pin evidence |
| 1 | Net-(POWER0-Pad1) | U$2.VIN |
| 5 | Net-(POWER0-Pad5) | U$2.3V |
| 6 | RESET_5V | IC1.9 (I), U$2.RESET (/RESET), U$4.B (S), U$4.B' (S1) |

## DIGITALS0 · Digital and card select

CARDCS_5V reaches IC1 alongside the host digital contacts.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | CARDCS_5V | IC1.11 (I), U$2.D4 |
| 1 | Net-(DIGITALS0-Pad1) | U$2.D7 |
| 2 | Net-(DIGITALS0-Pad2) | U$2.D6 |
| 3 | Net-(DIGITALS0-Pad3) | U$2.D5 |
| 5 | Net-(DIGITALS0-Pad5) | U$2.D3 |
| 6 | Net-(DIGITALS0-Pad6) | U$2.D2 |
| 7 | Net-(DIGITALS0-Pad7) | U$2.D1 |
| 8 | Net-(DIGITALS0-Pad8) | U$2.D0 |

## DIGITALS2 · Display and card SPI

Clock and MOSI reach IC1. MISO returns from the card. TFTCS_5V and TFTDC_5V control the panel.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | BTN1.COMMON1 (1), BTN1.COMMON2 (2), C1.2, C2.2, C3.2, C4.2, IC1.8 (VSS), IC2.2 (GND), POWER0.2, POWER0.3, Q1.E, U$1.13 (GND2) and 10 more in the pin evidence |
| 4 | MISO | U$2.D12, U$3.7 (DATA_OUT) |
| 5 | MOSI_5V | IC1.5 (I), U$2.D11 |
| 1 | Net-(DIGITALS2-Pad1) | U$2.AREF |
| 7 | Net-(DIGITALS2-Pad7) | U$2.D9 |
| 3 | SCK_5V | IC1.3 (I), U$2.D13 |
| 6 | TFTCS_5V | IC1.7 (I), U$2.D10 |
| 8 | TFTDC_5V | IC1.14 (I), U$2.D8 |
