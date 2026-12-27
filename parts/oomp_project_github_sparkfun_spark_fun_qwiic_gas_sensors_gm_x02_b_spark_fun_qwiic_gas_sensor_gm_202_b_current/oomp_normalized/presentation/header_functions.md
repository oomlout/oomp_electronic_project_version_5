# SparkFun Ethanol & Smoke Gas Sensor - GM-202B (Qwiic) · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** U1 VOUT feeds IC3. IC2 VH rail has R1 and R2 sense network. Sensor identity must remain distinct. PCB title GM-102B conflicts with schematic title and U1.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, ALERT, GND, SCL, SDA, VOUT · connects to J1 Qwiic_RA / J2 Qwiic_RA

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.1, C4.1, C5.1, IC2.1 (VIN), IC2.3 (EN), IC3.5 (VA), J1.2 (Pin_2), J2.2 (Pin_2), JP1.2 (B), JP2.2 (B), JP3.3 (C), JP4.1 (A) and 1 more in the pin evidence |
| 6 | ALERT | IC3.2 (ALERT) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D1.1 (K), IC2.2 (GND), IC3.7 (GND), J1.1 (Pin_1), J2.1 (Pin_1), JP3.1 (A), JP4.3 (C) and 3 more in the pin evidence |
| 4 | SCL | IC3.1 (SCL), J1.4 (Pin_4), J2.4 (Pin_4), R4.1 |
| 3 | SDA | IC3.8 (SDA), J1.3 (Pin_3), J2.3 (Pin_3), R5.1 |
| 5 | VOUT | IC3.4 (VIN), R6.2, U1.5 (S-) |
