# Adafruit 5in HDMI Backpack · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## BACKLITEPWM0 · Backlight control

U4 SHDN contact.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | N$52 | D3.A, R18.2, U4.4 (SHDN) |

## GND0 · Ground

Circuit ground shared with X2.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C2.2, C3.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 72 more in the pin evidence |

## JP3 · DDC power

5.0V shared with X1 and U2.

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5.0V | C20.1, R1.2, R3.2, R4.2, U2.4 (VCC), X1.18 (+5V) |

## JP4 · DDC clock

SCL alone reaches X1 and U2. SDA is on JP5.

[Highlight B40](functional_blocks.html#B40) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | SCL | R3.1, U2.1 (SCL), X1.15 (DCLK) |

## JP5 · DDC data

SDA alone reaches X1 and U2. SCL is on JP4.

[Highlight B41](functional_blocks.html#B41) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | SDA | R4.1, U2.3 (SDA), X1.16 (DDAT) |

## JP6 · Input rail

VIN at X2 feeds U3 and U4.

[Highlight B42](functional_blocks.html#B42) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VIN | C12.1, C13.1, C16.2, C24.+, C25.1, L1.P$1 (1), R18.1, U3.3 (IN), U4.5 (VIN), X2.VBUS |

## JP7 · Regulated rail

VDD comes from U3.

[Highlight B43](functional_blocks.html#B43) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VDD | C14.1, C15.1, C23.1, FB1.1 (P$1), FB2.1 (P$1), FB3.1 (P$1), FB4.1 (P$1), J1.4 (MS), LED2.A, LED3.A, SJ4.1, U3.2 (OUT) and 1 more in the pin evidence |
