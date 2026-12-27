# electric imp breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP5 · Supply selection contacts

VIN on pin 2 sits between Q1 source and VUSB. The selected supply depends on the jumper.

[Highlight B2](functional_blocks.html#B2) · Physical role `power_supply/source_selection`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(Q1-S) | Q1.2 (S) |
| 2 | VIN | C1.1, JP2.2, U2.2 (VIN), U2.3 (EN) |
| 3 | VUSB | X1.VBUS |

## JP2 · Supply input

Feed the input rail · Exposes GND, VIN

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C4.2, JP1.9, JP3.1, JP4.1, R3.1, U2.1 (PGND), U2.4 (AGND), U2.5 (FB), U2.PAD, U3.3 (GND) and 4 more in the pin evidence |
| 2 | VIN | C1.1, JP5.2, U2.2 (VIN), U2.3 (EN) |

## JP1 · Electric Imp expansion

PIN1, PIN2, PIN5, PIN7, PIN8 and PIN9 expose U4 I/O alongside CD, 3.3V and GND.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | 3.3V | C2.1, C4.1, L1.P$2 (2), R1.2, R2.2, U2.6 (VOS), U3.2 (VCC), U4.4 (VDD) |
| 7 | CD | R2.1, U4.CD |
| 9 | GND | C1.2, C2.2, C4.2, JP2.1, JP3.1, JP4.1, R3.1, U2.1 (PGND), U2.4 (AGND), U2.5 (FB), U2.PAD, U3.3 (GND) and 4 more in the pin evidence |
| 1 | PIN1 | U4.1 (1(CLK2/CTS1/TX3/SCL2)) |
| 2 | PIN2 | U4.2 (2(MISO1/MOSI2/RTS1/RX3/SDA2)) |
| 3 | PIN5 | U4.5 (5(SCLK1/SCLK2/TX2)) |
| 4 | PIN7 | U4.7 (7(MOSI1/MISO2/RX2)) |
| 5 | PIN8 | U4.8 (8(MOSI2/TX1/SCL1)) |
| 6 | PIN9 | U4.9 (9(MISO2/RX1/SDA1)) |
