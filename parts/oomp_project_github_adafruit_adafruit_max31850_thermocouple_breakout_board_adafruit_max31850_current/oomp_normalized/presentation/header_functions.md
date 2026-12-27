# Adafruit MAX31850 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · 1-Wire and address links

Pin 1 carries DATA to U1 DQ. Pins 2–5 expose A3–A0 at SJ4–SJ1 centres. Pins 6–8 carry 3.3V, VIN and GND.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | 3.3V | C2.1, U1.4 (VDD), U2.5 (OUT) |
| 5 | A0 | SJ1.2, U1.6 (AD0) |
| 4 | A1 | SJ2.2, U1.7 (AD1) |
| 3 | A2 | SJ3.2, U1.8 (AD2) |
| 2 | A3 | SJ4.2, U1.9 (AD3) |
| 1 | DATA | SJ1.3, SJ2.3, SJ3.3, SJ4.3, U1.5 (DQ) |
| 8 | GND | C1.2, C2.2, SJ1.1, SJ2.1, SJ3.1, SJ4.1, U1.1 (GND), U1.THERMAL (PAD), U2.2 (GND) |
| 7 | VIN | C1.1, U2.1 (IN), U2.3 (EN) |
