# esp32 thing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · GPIO and crystal

32K_XN and 32K_XP also meet Y2. Check loading and CHIP_PU. VUSB-RAW and V_BATT are distinct.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C10.1, C18.1, C20.1, C21.1, C22.1, C23.1, C25.1, J2.5, R1.2, R9.2, SJ2.2, SJ3.3 and 8 more in the pin evidence |
| 8 | 12 | U2.18 ((GPIO12/ADC2:5/TOUCH5/RTC15/SPIQ)MTDI) |
| 7 | 13 | U2.20 ((GPIO13/ADC2:4/TOUCH4/RTC14/SPID/U0CTS)MTCK) |
| 9 | 14 | U2.17 ((GPIO14/ADC2:6/TOUCH6/RTC16/SPICLK)MTMS) |
| 12 | 25 | U2.14 ((DAC1/ADC2:8/RTC6)GPIO25) |
| 11 | 26 | U2.15 ((DAC2/ADC2:9/RTC7)GPIO26) |
| 10 | 27 | U2.16 ((ADC2:7/TOUCH7/RTC17)GPIO27) |
| 15 | 32K_XN | C26.2, U2.13 (32K_XN(GPIO33/ADC1:5/TOUCH8/RTC8)), Y2.P$2 (2) |
| 16 | 32K_XP | C9.2, U2.12 (32K_XP(GPIO32/ADC1:4/TOUCH9/RTC9)), Y2.P$1 (1) |
| 14 | 34 | U2.10 (VDET_1(GPI34/ADC1:6)) |
| 13 | 35 | U2.11 (VDET_2(GPI35/ADC1:7)) |
| 20 | 36 | C1.2, U2.5 (SENSOR_VP(GPI36/ADC1:0/RTC0)) |
| 19 | 37 | C1.1, U2.6 (SENSOR_CAPP(GPI37/ADC1:1/RTC1)) |
| 18 | 38 | C2.1, U2.7 (SENSOR_CAPN(GPI38/ADC1:2/RTC2)) |
| 17 | 39 | C2.2, U2.8 (SENSOR_VN(GPI39/ADC1:3/RTC3)) |
| 6 | CHIP_PU | Q2.3 (C), R1.1, S1.3 (2), S1.4 (2), U2.9 (CHIP_PU) |
| 1 | GND | C3.1, C4.1, C5.1, C6.2, C7.2, C9.1, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2 and 37 more in the pin evidence |
| 4 | GND | C3.1, C4.1, C5.1, C6.2, C7.2, C9.1, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2 and 37 more in the pin evidence |
| 2 | VUSB-RAW | C11.1, F1.1, J2.2, JP15.VBUS (VCC) |
| 3 | V_BATT | C6.1, J2.3, JP2.2, Q1.3 (D), U1.3 (VBAT) |

## J2 · GPIO and serial

U0RXD and U0TXD share U4. Check boot straps and the raw USB and battery rails.

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | 0 | Q2.6 (C), R9.1, S2.3 (2), S2.4 (2), U2.23 ((ADC2:1/TOUCH1/RTC11/CLK_OUT1)GPIO0) |
| 10 | 2 | U2.22 ((ADC2:2/TOUCH2/RTC12/SPIWP)GPIO2) |
| 5 | 3.3V | C10.1, C18.1, C20.1, C21.1, C22.1, C23.1, C25.1, J1.5, R1.2, R9.2, SJ2.2, SJ3.3 and 8 more in the pin evidence |
| 8 | 4 | U2.24 ((ADC2:0/TOUCH0/RTC10/SPIHD)GPIO4) |
| 12 | 5 | D4.A, U2.34 ((VSPICS0/HS1_DATA6)GPIO5) |
| 11 | 15 | U2.21 ((GPIO15/ADC2:3/TOUCH3/RTC13/SPICSO/U0RTS)MTDO) |
| 6 | 16 | U2.25 ((HS1_DATA4)GPIO16) |
| 7 | 17 | U2.27 ((HS1_DATA5)GPIO17) |
| 13 | 18 | U2.35 ((VSPICLK/HS1_DATA7)GPIO18) |
| 15 | 19 | U2.38 ((VSPIQ/HS2_DATA2)GPIO19) |
| 19 | 21 | U2.42 ((VSPIHD/HS2_CMD)GPIO21) |
| 16 | 22 | U2.39 ((VSPIWP/HS2_CLK)GPIO22) |
| 14 | 23 | U2.36 (GPIO23) |
| 1 | GND | C3.1, C4.1, C5.1, C6.2, C7.2, C9.1, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2 and 36 more in the pin evidence |
| 20 | GND | C3.1, C4.1, C5.1, C6.2, C7.2, C9.1, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2 and 36 more in the pin evidence |
| 4 | GND | C3.1, C4.1, C5.1, C6.2, C7.2, C9.1, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2 and 36 more in the pin evidence |
| 17 | U0RXD | U2.40 ((GPIO3/CLK_OUT2/HS2_DATA0)U0RXD), U4.20 (TXD) |
| 18 | U0TXD | U2.41 ((GPIO1/CLK_OUT3/HS2_DATA1)U0TXD), U4.4 (RXD) |
| 2 | VUSB-RAW | C11.1, F1.1, J1.2, JP15.VBUS (VCC) |
| 3 | V_BATT | C6.1, J1.3, JP2.2, Q1.3 (D), U1.3 (VBAT) |
