# Adafruit ADXL377 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Acceleration and self-test

Pins 1–7 carry VIN, 3.3V, GND, SELFTEST, ZOUT, YOUT and XOUT. Each axis has its own 10 nF shunt capacitor.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C4.1 (P$1), U1.14 (VCC), U1.15 (VCC), U2.5 (OUT) |
| 3 | GND | C1.2 (P$2), C2.2 (P$2), C3.2 (P$2), C4.2 (P$2), C5.2 (P$2), U1.1 (RSVRD(GND)), U1.3 (RSVRD(GND)), U1.6 (GND), U1.7 (GND), U2.2 (GND) |
| 4 | SELFTEST | U1.2 (SELFTEST) |
| 1 | VIN | C5.1 (P$1), U2.1 (IN), U2.3 (EN) |
| 7 | XOUT | C3.1 (P$1), U1.5 (XOUT) |
| 6 | YOUT | C2.1 (P$1), U1.4 (YOUT) |
| 5 | ZOUT | C1.1 (P$1), U1.16 (ZOUT) |
