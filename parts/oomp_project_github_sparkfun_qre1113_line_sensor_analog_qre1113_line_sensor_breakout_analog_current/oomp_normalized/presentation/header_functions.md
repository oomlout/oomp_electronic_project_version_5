# SparkFun QRE1113 Analog · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Reflectance output

Pin 2 reads the QRE1113 collector at U1.3 with R2 on OUT, between supply and return.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | U1.2 (K), U1.4 (E) |
| 2 | OUT | R2.2, U1.3 (C) |
| 1 | VCC | R1.2, R2.1 |
