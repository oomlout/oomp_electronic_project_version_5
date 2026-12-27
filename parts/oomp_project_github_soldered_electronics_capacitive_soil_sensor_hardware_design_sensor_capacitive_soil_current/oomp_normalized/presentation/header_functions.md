# Capacitive Soil Sensor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## K1 · Soil sensor analog output

OUT comes from U2 OUTA with feedback through R11 and R10. Pins 2 and 3 carry VCC and GND.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.1, C3.1, C4.1, C7.2, C8.2, PAD2.1, R1.2, R7.1, R8.3, U1.1 (GND), U2.4 (VSS) and 1 more in the pin evidence |
| 1 | OUT | R11.2, U2.1 (OUTA) |
| 2 | VCC | C3.2, C8.1, R3.2, R8.1, U1.4 (RESET), U1.8 (VDD), U2.8 (VDD) |
