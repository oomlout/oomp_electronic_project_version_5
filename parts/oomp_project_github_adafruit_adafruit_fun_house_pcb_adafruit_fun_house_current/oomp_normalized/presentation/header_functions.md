# Adafruit Fun House · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm U1 sensor. DPS3 value on a BMP280_COMBO device is insufficient to identify the fitted part.

## JP1 · PIR sensor

PIR_SENSE shares both sites. R14 returns it to GND. Check connector choice.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, C3.1, C4.1, C5.1, C7.1, C9.2, C10.1, C12.1, C13.1, C17.1, CONN1.2 (V+), DS0.3 (VDD) and 29 more in the pin evidence |
| 2 | 3.3V | C2.1, C3.1, C4.1, C5.1, C7.1, C9.2, C10.1, C12.1, C13.1, C17.1, CONN1.2 (V+), DS0.3 (VDD) and 29 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C9.1, C10.2, C11.2, C12.2, C13.2 and 89 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C9.1, C10.2, C11.2, C12.2, C13.2 and 89 more in the pin evidence |
| 3 | PIR_SENSE | JP2.3, JP2.4, JP2.T3 (3), JP2.T4 (4), R14.2, U3.19 (IO16) |
| 4 | PIR_SENSE | JP2.3, JP2.4, JP2.T3 (3), JP2.T4 (4), R14.2, U3.19 (IO16) |

## JP2 · PIR sensor

PIR_SENSE shares both sites. R14 returns it to GND. Check connector choice.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, C3.1, C4.1, C5.1, C7.1, C9.2, C10.1, C12.1, C13.1, C17.1, CONN1.2 (V+), DS0.3 (VDD) and 27 more in the pin evidence |
| 2 | 3.3V | C2.1, C3.1, C4.1, C5.1, C7.1, C9.2, C10.1, C12.1, C13.1, C17.1, CONN1.2 (V+), DS0.3 (VDD) and 27 more in the pin evidence |
| T1 | 3.3V | C2.1, C3.1, C4.1, C5.1, C7.1, C9.2, C10.1, C12.1, C13.1, C17.1, CONN1.2 (V+), DS0.3 (VDD) and 27 more in the pin evidence |
| T2 | 3.3V | C2.1, C3.1, C4.1, C5.1, C7.1, C9.2, C10.1, C12.1, C13.1, C17.1, CONN1.2 (V+), DS0.3 (VDD) and 27 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C9.1, C10.2, C11.2, C12.2, C13.2 and 87 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C9.1, C10.2, C11.2, C12.2, C13.2 and 87 more in the pin evidence |
| T5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C9.1, C10.2, C11.2, C12.2, C13.2 and 87 more in the pin evidence |
| T6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C9.1, C10.2, C11.2, C12.2, C13.2 and 87 more in the pin evidence |
| 3 | PIR_SENSE | JP1.3, JP1.4, R14.2, U3.19 (IO16) |
| 4 | PIR_SENSE | JP1.3, JP1.4, R14.2, U3.19 (IO16) |
| T3 | PIR_SENSE | JP1.3, JP1.4, R14.2, U3.19 (IO16) |
| T4 | PIR_SENSE | JP1.3, JP1.4, R14.2, U3.19 (IO16) |
