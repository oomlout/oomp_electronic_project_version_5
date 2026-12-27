# Adafruit Neo Trellis 4x4 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Keypad extension

SCL and SDA share X2 and the translated controller bus. INT comes from IC2. VIN feeds the pixels.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.1, C2.1, C3.1, C4.1, C7.2, C8.2, IC2.23 (GND), IC2.THERM (GND), IC3.1 (OE), IC3.3 (GND), JP2.3, JP3.3 and 24 more in the pin evidence |
| 1 | INT | IC2.17 (PA27/I7), JP2.1, JP3.1, JP4.1, R3.1 |
| 4 | SCL | JP2.4, JP3.4, JP4.4, Q1.3 (D), R8.1, X2.4 (SCL) |
| 5 | SDA | JP2.5, JP3.5, JP4.5, Q2.3 (D), R6.1, X2.3 (SDA) |
| 2 | VIN | C1.2, C2.2, C3.2, C4.2, IC3.5 (VCC), JP2.2, JP3.2, JP4.2, LED1.2 (VDD), LED2.2 (VDD), LED3.2 (VDD), LED4.2 (VDD) and 16 more in the pin evidence |

## JP2 · Keypad extension

SCL and SDA share X2 and the translated controller bus. INT comes from IC2. VIN feeds the pixels.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.1, C2.1, C3.1, C4.1, C7.2, C8.2, IC2.23 (GND), IC2.THERM (GND), IC3.1 (OE), IC3.3 (GND), JP1.3, JP3.3 and 24 more in the pin evidence |
| 1 | INT | IC2.17 (PA27/I7), JP1.1, JP3.1, JP4.1, R3.1 |
| 4 | SCL | JP1.4, JP3.4, JP4.4, Q1.3 (D), R8.1, X2.4 (SCL) |
| 5 | SDA | JP1.5, JP3.5, JP4.5, Q2.3 (D), R6.1, X2.3 (SDA) |
| 2 | VIN | C1.2, C2.2, C3.2, C4.2, IC3.5 (VCC), JP1.2, JP3.2, JP4.2, LED1.2 (VDD), LED2.2 (VDD), LED3.2 (VDD), LED4.2 (VDD) and 16 more in the pin evidence |

## JP3 · Keypad extension

SCL and SDA share X2 and the translated controller bus. INT comes from IC2. VIN feeds the pixels.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.1, C2.1, C3.1, C4.1, C7.2, C8.2, IC2.23 (GND), IC2.THERM (GND), IC3.1 (OE), IC3.3 (GND), JP1.3, JP2.3 and 24 more in the pin evidence |
| 1 | INT | IC2.17 (PA27/I7), JP1.1, JP2.1, JP4.1, R3.1 |
| 4 | SCL | JP1.4, JP2.4, JP4.4, Q1.3 (D), R8.1, X2.4 (SCL) |
| 5 | SDA | JP1.5, JP2.5, JP4.5, Q2.3 (D), R6.1, X2.3 (SDA) |
| 2 | VIN | C1.2, C2.2, C3.2, C4.2, IC3.5 (VCC), JP1.2, JP2.2, JP4.2, LED1.2 (VDD), LED2.2 (VDD), LED3.2 (VDD), LED4.2 (VDD) and 16 more in the pin evidence |

## JP4 · Keypad extension

SCL and SDA share X2 and the translated controller bus. INT comes from IC2. VIN feeds the pixels.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.1, C2.1, C3.1, C4.1, C7.2, C8.2, IC2.23 (GND), IC2.THERM (GND), IC3.1 (OE), IC3.3 (GND), JP1.3, JP2.3 and 24 more in the pin evidence |
| 1 | INT | IC2.17 (PA27/I7), JP1.1, JP2.1, JP3.1, R3.1 |
| 4 | SCL | JP1.4, JP2.4, JP3.4, Q1.3 (D), R8.1, X2.4 (SCL) |
| 5 | SDA | JP1.5, JP2.5, JP3.5, Q2.3 (D), R6.1, X2.3 (SDA) |
| 2 | VIN | C1.2, C2.2, C3.2, C4.2, IC3.5 (VCC), JP1.2, JP2.2, JP3.2, LED1.2 (VDD), LED2.2 (VDD), LED3.2 (VDD), LED4.2 (VDD) and 16 more in the pin evidence |
