# Adafruit bq25185 with 3.3 V Output · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Verify IC1 TLV62569 versus AP3429/A and L1 252012CDMCDDS-2R2MC versus NRH2412T.

## JP3 · USB data

Access the USB data pair · Exposes 3.3V, D+, D-, EN, GND, VBAT, VBUS and more · connects to X2 USB C / IC1 TLV62569

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | 3.3V | C3.1, C5.1, JP2.3, L1.2, R8.2, R10.2 |
| 4 | D+ | X2.A6 (D+), X2.B6 (D+) |
| 3 | D- | X2.A7 (D-), X2.B7 (D-) |
| 8 | EN | IC1.1 (EN), R7.2 |
| 5 | GND | C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, IC1.2 (GND), IC2.4 (/CE), IC2.5 (GND), IC2.PAD (GND), JP2.2, LED3.C and 12 more in the pin evidence |
| 6 | VBAT | C8.1, IC2.2 (VBAT), VBAT0.2 |
| 2 | VBUS | D2.A, X2.A4B9 (VBUS), X2.B4A9 (VBUS) |
| 1 | VIN | D1.A |
