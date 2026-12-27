# Tiny Reflow Controller · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm SW1 and SW2 fit. Both have IT-1109S values on IT-1102W footprints.

## J6 · USB power

GND to U1. VUSB to F1.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C4.2, C5.2, C6.2, C8.2, C9.2, C10.1, C11.2, C12.2, C13.2, C14.2 and 27 more in the pin evidence |
| 1 | VUSB | F1.1, J3.1 (VBUS) |

## J7 · Reset

/RST to U1. GND to U1.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | /RST | C7.2, D3.2 (A), J4.5, R9.1, U1.29 ((PCINT14/~{RESET})PC6) |
| 2 | GND | C1.2, C2.2, C4.2, C5.2, C6.2, C8.2, C9.2, C10.1, C11.2, C12.2, C13.2, C14.2 and 27 more in the pin evidence |

## J8 · Digital inputs

/D3 to U1. GND to U1.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | /D3 | R4.2, SW1.3, SW1.4, U1.1 ((PCINT19/OC2B/INT1)PD3) |
| 2 | GND | C1.2, C2.2, C4.2, C5.2, C6.2, C8.2, C9.2, C10.1, C11.2, C12.2, C13.2, C14.2 and 27 more in the pin evidence |

## J9 · Digital inputs

/D2 to U1. GND to U1.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | /D2 | R5.2, SW2.1, SW2.2, U1.32 ((PCINT18/INT0)PD2) |
| 2 | GND | C1.2, C2.2, C4.2, C5.2, C6.2, C8.2, C9.2, C10.1, C11.2, C12.2, C13.2, C14.2 and 27 more in the pin evidence |

## J10 · I2C and power

/SCL to U1. /SDA to U1. 3V3 to U1. GND to U1.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | /SCL | R1.2, U1.28 ((PCINT13/SCL/ADC5)PC5) |
| 1 | /SDA | R11.2, U1.27 ((PCINT12/SDA/ADC4)PC4) |
| 3 | 3V3 | C5.1, C6.1, C8.1, C9.1, C10.2, C11.1, C13.1, C19.1, D3.1 (K), J4.2, L2.2, R1.1 and 11 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C4.2, C5.2, C6.2, C8.2, C9.2, C10.1, C11.2, C12.2, C13.2, C14.2 and 27 more in the pin evidence |

## J4 · AVR programming

D11, D12 and D13 share U3 and the AVR programmer. Check RST, 3V3 and GND.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header/isp`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | /D11 | U1.15 ((PCINT3/OC2A/MOSI)PB3), U3.12 (SDI) |
| 1 | /D12 | U1.16 ((PCINT4/MISO)PB4), U3.11 (SDO) |
| 3 | /D13 | U1.17 ((PCINT5/SCK)PB5), U3.10 (SCK) |
| 5 | /RST | C7.2, D3.2 (A), J7.1 (Pin_1), R9.1, U1.29 ((PCINT14/~{RESET})PC6) |
| 2 | 3V3 | C5.1, C6.1, C8.1, C9.1, C10.2, C11.1, C13.1, C19.1, D3.1 (K), J10.3 (Pin_3), L2.2, R1.1 and 11 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C4.2, C5.2, C6.2, C8.2, C9.2, C10.1, C11.2, C12.2, C13.2, C14.2 and 27 more in the pin evidence |
