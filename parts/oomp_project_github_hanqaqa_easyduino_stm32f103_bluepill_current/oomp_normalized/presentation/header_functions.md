# STM32F103 Bluepill · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Bluepill USB and I/O

USB_D+ and USB_D- share J1. PA8 to PA10, PA15 and selected PB lines reach U2 beside 3.3V and 5V.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 20 | +3.3V | C1.1, C2.1, C3.1, C4.1, C6.1, J3.3 (Pin_3), J4.1 (Pin_1), R5.2, R6.1, R7.1, SW1.1, U1.2 (VO) and 4 more in the pin evidence |
| 18 | +5V | C5.1, J1.A4 (VBUS), J1.A9 (VBUS), J1.B4 (VBUS), J1.B9 (VBUS), U1.3 (VI) |
| 5 | /PA8 | U2.29 (PA8) |
| 6 | /PA9 | U2.30 (PA9) |
| 7 | /PA10 | U2.31 (PA10) |
| 10 | /PA15 | U2.38 (PA15) |
| 11 | /PB3 | U2.39 (PB3) |
| 12 | /PB4 | U2.40 (PB4) |
| 13 | /PB5 | U2.41 (PB5) |
| 14 | /PB6 | U2.42 (PB6) |
| 15 | /PB7 | U2.43 (PB7) |
| 16 | /PB8 | U2.45 (PB8) |
| 17 | /PB9 | U2.46 (PB9) |
| 1 | /PB12 | U2.25 (PB12) |
| 2 | /PB13 | U2.26 (PB13) |
| 3 | /PB14 | U2.27 (PB14) |
| 4 | /PB15 | U2.28 (PB15) |
| 9 | /USB_D+ | J1.A6 (D+), J1.B6 (D+), R5.1, U2.33 (PA12) |
| 8 | /USB_D- | J1.A7 (D-), J1.B7 (D-), U2.32 (PA11) |
| 19 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, D1.1 (K) and 18 more in the pin evidence |

## J3 · Bluepill reset and I/O

NRST, PA0 to PA7, selected PB pins and PC13 to PC15 reach U2. Check oscillator loading and VBAT.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | +3.3V | C1.1, C2.1, C3.1, C4.1, C6.1, J2.20 (Pin_20), J4.1 (Pin_1), R5.2, R6.1, R7.1, SW1.1, U1.2 (VO) and 4 more in the pin evidence |
| 4 | /NRST | C9.1, SW2.2, U2.7 (NRST) |
| 16 | /PA0 | U2.10 (PA0) |
| 15 | /PA1 | U2.11 (PA1) |
| 14 | /PA2 | U2.12 (PA2) |
| 13 | /PA3 | U2.13 (PA3) |
| 12 | /PA4 | U2.14 (PA4) |
| 11 | /PA5 | U2.15 (PA5) |
| 10 | /PA6 | U2.16 (PA6) |
| 9 | /PA7 | U2.17 (PA7) |
| 8 | /PB0 | U2.18 (PB0) |
| 7 | /PB1 | U2.19 (PB1) |
| 6 | /PB10 | U2.21 (PB10) |
| 5 | /PB11 | U2.22 (PB11) |
| 19 | /PC13 | D2.1 (K), U2.2 (PC13) |
| 18 | /PC14 | C10.1, U2.3 (PC14), Y2.1 |
| 17 | /PC15 | C11.1, U2.4 (PC15), Y2.2 |
| 20 | /VBAT | U2.1 (VBAT) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, D1.1 (K) and 17 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, D1.1 (K) and 17 more in the pin evidence |

## J4 · SWD debug

SWDIO and SWCLK reach the controller. Check reset and target supply before attaching a probe.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +3.3V | C1.1, C2.1, C3.1, C4.1, C6.1, J2.20 (Pin_20), J3.3 (Pin_3), R5.2, R6.1, R7.1, SW1.1, U1.2 (VO) and 4 more in the pin evidence |
| 3 | /SWCLK | U2.37 (PA14) |
| 2 | /SWDIO | U2.34 (PA13) |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, D1.1 (K) and 18 more in the pin evidence |
