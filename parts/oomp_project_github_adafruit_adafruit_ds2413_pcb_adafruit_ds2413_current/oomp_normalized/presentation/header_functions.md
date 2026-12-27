# Adafruit DS2413 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## CN1 · 1-Wire and switched I/O

Pin 3 connects to DS2413 IO. Pins 2 and 1 reach PIOA and PIOB alongside ground.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | U1.1 (GND), U1.5 (GND) |
| 3 | IO | U1.2 (IO) |
| 2 | PIOA | U1.6 (PIOA) |
| 1 | PIOB | U1.4 (PIOB) |
