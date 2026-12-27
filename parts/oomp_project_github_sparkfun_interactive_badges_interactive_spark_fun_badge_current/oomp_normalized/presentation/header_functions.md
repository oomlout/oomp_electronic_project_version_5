# Interactive Spark Fun Badge · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Digital I/O

Connect external digital inputs or outputs · Exposes D3, D4, D5, D6, D7, D8 · connects to U1 ATMEGA328P

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| DTR | D3 | U1.1 (PD3(INT1)) |
| RXI | D4 | U1.2 (PD4(XCK/T0)) |
| TXO | D5 | U1.9 (PD5(T1)) |
| VCC | D6 | U1.10 (PD6(AIN0)) |
| CTS | D7 | U1.11 (PD7(AIN1)) |
| GND | D8 | U1.12 (PB0(ICP)) |

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes A0, A1, A2, A3, A6, A7, SCL and more · connects to U1 ATMEGA328P

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | U1.23 (PC0(ADC0)) |
| 2 | A1 | U1.24 (PC1(ADC1)) |
| 3 | A2 | U1.25 (PC2(ADC2)) |
| 4 | A3 | U1.26 (PC3(ADC3)) |
| 7 | A6 | U1.19 (ADC6) |
| 8 | A7 | U1.22 (ADC7) |
| 6 | SCL | U1.28 (PC5(ADC5/SCL)) |
| 5 | SDA | U1.27 (PC4(ADC4/SDA)) |
