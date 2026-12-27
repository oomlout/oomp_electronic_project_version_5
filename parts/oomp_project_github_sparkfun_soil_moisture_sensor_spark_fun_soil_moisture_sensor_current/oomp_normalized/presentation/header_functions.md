# Spark Fun Soil Moisture Sensor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Soil signal, optional header

DNP polar header. Pins 1–3 carry VCC, GND and SIG from Q1 emitter. JP2 uses the opposite outer pin order.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | JP2.2, R1.1 |
| 3 | SIG | JP2.1, Q1.2 (E), R1.2 |
| 1 | VCC | JP2.3, Q1.3 (C), R2.2 |
