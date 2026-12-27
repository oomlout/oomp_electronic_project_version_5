# Raspberry Pi Pico 2040 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · Pico low GPIO

GPIO0 through GPIO15 reach U2 interleaved with ground contacts.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | /GPIO0 | U2.2 (GPIO0) |
| 2 | /GPIO1 | U2.3 (GPIO1) |
| 4 | /GPIO2 | U2.4 (GPIO2) |
| 5 | /GPIO3 | U2.5 (GPIO3) |
| 6 | /GPIO4 | U2.6 (GPIO4) |
| 7 | /GPIO5 | U2.7 (GPIO5) |
| 9 | /GPIO6 | U2.8 (GPIO6) |
| 10 | /GPIO7 | U2.9 (GPIO7) |
| 11 | /GPIO8 | U2.11 (GPIO8) |
| 12 | /GPIO9 | U2.12 (GPIO9) |
| 14 | /GPIO10 | U2.13 (GPIO10) |
| 15 | /GPIO11 | U2.14 (GPIO11) |
| 16 | /GPIO12 | U2.15 (GPIO12) |
| 17 | /GPIO13 | U2.16 (GPIO13) |
| 19 | /GPIO14 | U2.17 (GPIO14) |
| 20 | /GPIO15 | U2.18 (GPIO15) |
| 13 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 33 more in the pin evidence |
| 18 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 33 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 33 more in the pin evidence |
| 8 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 33 more in the pin evidence |

## J4 · Pico ADC and GPIO

GPIO16 through GPIO22 and GPIO26 through GPIO29 reach U2. Verify ADC0 to ADC3 loading and VBUS, VCC and 3.3V.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | +3.3V | C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, C11.1, C12.1, C14.1, C15.1, R10.1 and 14 more in the pin evidence |
| 5 | +3.3V | C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, C11.1, C12.1, C14.1, C15.1, R10.1 and 14 more in the pin evidence |
| 6 | +3.3V | C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, C11.1, C12.1, C14.1, C15.1, R10.1 and 14 more in the pin evidence |
| 20 | /GPIO16 | U2.27 (GPIO16) |
| 19 | /GPIO17 | U2.28 (GPIO17) |
| 17 | /GPIO18 | U2.29 (GPIO18) |
| 16 | /GPIO19 | U2.30 (GPIO19) |
| 15 | /GPIO20 | U2.31 (GPIO20) |
| 14 | /GPIO21 | U2.32 (GPIO21) |
| 12 | /GPIO22 | U2.34 (GPIO22) |
| 11 | /GPIO26_ADC0 | U2.38 (GPIO26_ADC0) |
| 10 | /GPIO27_ADC1 | U2.39 (GPIO27_ADC1) |
| 9 | /GPIO28_ADC2 | U2.40 (GPIO28_ADC2) |
| 7 | /GPIO29_ADC3 | U2.41 (GPIO29_ADC3) |
| 13 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 33 more in the pin evidence |
| 18 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 33 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 33 more in the pin evidence |
| 8 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 33 more in the pin evidence |
| 1 | VBUS | D1.2 (A), J1.A4 (VBUS), J1.A9 (VBUS), J1.B4 (VBUS), J1.B9 (VBUS), R3.2 |
| 2 | VCC | C13.1, D1.1 (K), TP1.1, U1.3 (VI) |

## J5 · SWD debug

SWCLK and SWD join U2 and J6. Ground is the third contact.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | /SWCLK | J6.1 (Pin_1), TP5.1, U2.24 (SWCLK) |
| 3 | /SWD | J6.3 (Pin_3), TP6.1, U2.25 (SWD) |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 36 more in the pin evidence |
