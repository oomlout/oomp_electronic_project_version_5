# Spark Fun Lipo Fuel Gauge · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP5 · Battery access

Access the battery connections · Exposes GND, V_BATT

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, JP1.1 (-), JP4.2, R4.1, U2.1 (CTG), U2.4 (GND), U2.EP (GND) |
| 1 | V_BATT | JP1.2 (+), R1.1, R2.2 |

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes QST, SCL, SDA · connects to U2 MAX1704X / R5 2.2k

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | QST | R4.2, U2.6 (QST) |
| 2 | SCL | R5.1, U2.7 (SCL) |
| 1 | SDA | R6.1, U2.8 (SDA) |

## JP4 · Fuel gauge alert

ALT reaches U2 ALT alongside VCC and GND.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | ALT | R3.1, U2.5 (ALT) |
| 2 | GND | C1.2, C2.2, JP1.1 (-), JP5.2, R4.1, U2.1 (CTG), U2.4 (GND), U2.EP (GND) |
| 1 | VCC | I2C0.2, R3.2 |
