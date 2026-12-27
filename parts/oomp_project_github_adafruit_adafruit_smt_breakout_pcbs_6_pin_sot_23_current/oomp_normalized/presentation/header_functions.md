# 6 pin SOT 23 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Pin adapter

Adapt between contact patterns · See pad mapping · connects to U$1 LT3426 / Q1 MOSFET-NREFLOW

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | Net-(Q1-G) | Q1.1 (G), U$1.5 (VOUT) |
| 3 | Net-(Q1-S) | Q1.2 (S), U$1.4 (/SHDN) |
| 1 | Net-(Q2-D) | Q2.3 (D), U$1.6 (VIN) |

## JP2 · Pin adapter

Adapt between contact patterns · Exposes GND · connects to U$1 LT3426 / Q1 MOSFET-NREFLOW

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | Q2.1 (G), U$1.2 (GND) |
| 3 | Net-(Q1-D) | Q1.3 (D), U$1.3 (FB) |
| 1 | Net-(Q2-S) | Q2.2 (S), U$1.1 (SW) |
