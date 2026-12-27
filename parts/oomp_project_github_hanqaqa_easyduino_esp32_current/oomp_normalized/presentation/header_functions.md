# ESP32 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U4 · DevKitC access

Access U2 GPIO and EN, including boot GPIO0, UART GPIO1/3 shared with U1 and supply rails. Six SD-labelled pins stay open.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/host/esp32`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +3.3V | C5.1, C6.1, C8.1, R1.1, U2.2 (3V3), U3.2 (VO) |
| 2 | /EN | C4.1, C9.1, Q1.2 (C), R1.2, SW1.2, U2.3 (EN/CHIP_PU) |
| 25 | /GPIO0 | C10.1, Q2.2 (C), SW2.2, U2.25 (GPIO0/BOOT/ADC2_CH1) |
| 35 | /GPIO1 | U1.25 (RXD), U2.35 (U0TXD/GPIO1) |
| 24 | /GPIO2 | U2.24 (ADC2_CH2/GPIO2) |
| 34 | /GPIO3 | U1.26 (TXD), U2.34 (U0RXD/GPIO3) |
| 26 | /GPIO4 | U2.26 (ADC2_CH0/GPIO4) |
| 29 | /GPIO5 | U2.29 (GPIO5) |
| 13 | /GPIO12 | U2.14 (MTDI/GPIO12/ADC2_CH5) |
| 15 | /GPIO13 | U2.16 (MTCK/GPIO13/ADC2_CH4) |
| 12 | /GPIO14 | U2.13 (MTMS/GPIO14/ADC2_CH6) |
| 23 | /GPIO15 | U2.23 (MTDO/GPIO15/ADC2_CH3) |
| 27 | /GPIO16 | U2.27 (GPIO16) |
| 28 | /GPIO17 | U2.28 (GPIO17) |
| 30 | /GPIO18 | U2.30 (GPIO18) |
| 31 | /GPIO19 | U2.31 (GPIO19) |
| 33 | /GPIO21 | U2.33 (GPIO21) |
| 36 | /GPIO22 | U2.36 (GPIO22) |
| 37 | /GPIO23 | U2.37 (GPIO23) |
| 9 | /GPIO25 | U2.10 (DAC_1/ADC2_CH8/GPIO25) |
| 10 | /GPIO26 | U2.11 (DAC_2/ADC2_CH9/GPIO26) |
| 11 | /GPIO27 | U2.12 (ADC2_CH7/GPIO27) |
| 7 | /GPIO32 | U2.8 (32K_XP/GPIO32/ADC1_CH4) |
| 8 | /GPIO33 | U2.9 (32K_XN/GPIO33/ADC1_CH5) |
| 5 | /GPIO34 | U2.6 (GPIO34/ADC1_CH6) |
| 6 | /GPIO35 | U2.7 (GPIO35/ADC1_CH7) |
| 3 | /GPIO36 | U2.4 (SENSOR_VP/GPIO36/ADC1_CH0) |
| 4 | /GPIO39 | U2.5 (SENSOR_VN/GPIO39/ADC1_CH3) |
| 14 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D1.1 (A), D2.1 (K) and 17 more in the pin evidence |
| 32 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D1.1 (A), D2.1 (K) and 17 more in the pin evidence |
| 38 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D1.1 (A), D2.1 (K) and 17 more in the pin evidence |
| 19 | VBUS | C1.1, C2.1, C7.1, D1.4 (K), J1.A4 (VBUS), J1.A9 (VBUS), J1.B4 (VBUS), J1.B9 (VBUS), R6.2, R8.2, U1.7 (VREGIN), U1.8 (VBUS) and 1 more in the pin evidence |
| 18 | unconnected-(U4-CMD-Pad18) | — |
| 20 | unconnected-(U4-SD_CLK/GPIO6-Pad20) | — |
| 21 | unconnected-(U4-SD_DATA0/GPIO7-Pad21) | — |
| 22 | unconnected-(U4-SD_DATA1/GPIO8-Pad22) | — |
| 16 | unconnected-(U4-SD_DATA2/GPIO9-Pad16) | — |
| 17 | unconnected-(U4-SD_DATA3/GPIO10-Pad17) | — |
