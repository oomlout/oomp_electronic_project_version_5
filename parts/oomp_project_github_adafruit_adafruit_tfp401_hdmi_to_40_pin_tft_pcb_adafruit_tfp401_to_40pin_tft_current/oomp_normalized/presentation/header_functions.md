# Adafruit TFP401 to 40pin TFT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm the 40-way X3 connector. Value XF2-40-RARBT uses footprint 4-1734839-0.

## JP1 · Backlight control

U4 SHDN and ground. Check the control bias before driving.

[Highlight B41](functional_blocks.html#B41) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C2.2, C3.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 75 more in the pin evidence |
| 2 | N$52 | D3.A, R18.2, U4.4 (SHDN) |

## JP2 · Input rail

VIN and GND share X2 and the U3 and U4 inputs.

[Highlight B42](functional_blocks.html#B42) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C2.2, C3.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 75 more in the pin evidence |
| 1 | VIN | C12.1, C13.1, C16.2, C26.+, L1.P$1 (1), R18.1, U3.3 (IN), U4.5 (VIN), X2.VBUS |

## JP6 · Regulator output

VDD from U3 and ground.

[Highlight B43](functional_blocks.html#B43) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C2.2, C3.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 75 more in the pin evidence |
| 1 | VDD | C14.1, C15.1, C23.1, FB1.1 (P$1), FB2.1 (P$1), FB3.1 (P$1), FB4.1 (P$1), LED2.A, LED3.A, SJ6.1, U3.2 (OUT), U3.4 (OUT) and 1 more in the pin evidence |

## JP7 · Display data bus

SCL and SDA join X1 and U2. The 5.0V contact is separate from VIN.

[Highlight B44](functional_blocks.html#B44) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5.0V | C20.1, R1.2, R3.2, R4.2, U2.4 (VCC), X1.18 (+5V) |
| 2 | GND | C2.2, C3.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 75 more in the pin evidence |
| 3 | SCL | R3.1, U2.1 (SCL), X1.15 (DCLK) |
| 4 | SDA | R4.1, U2.3 (SDA), X1.16 (DDAT) |
