# SparkFun Thing Plus - RA6M5 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Thing Plus I/O

D15 and D16 share J3. D17 to D19 expose SPI with debug functions on D17/D18. D20/D21 carry UART. Check A0 to A5 and VREF1.

[Highlight B45](functional_blocks.html#B45) · Physical role `connector/header/thing_plus`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 27 | 3.3V | BAT0.1, C2.1, C3.1, C4.1, C5.1, C6.1, FB1.1, R8.2, R14.2, RN1.10 (2), RN1.11 (2), RN3.1 and 27 more in the pin evidence |
| 24 | A0/DAC0/D7 | U1.85 (P014/AN012/DA0) |
| 23 | A1/DAC1/D8 | U1.84 (P015/AN013/DA1) |
| 22 | A2/D9 | U1.81 (P505/AN121/RXD6/QIO3) |
| 21 | A3/D10 | U1.80 (P504/AN120/USB_ID/QIO2/SCK6) |
| 20 | A4/D11 | U1.79 (P503/AN119/USB_EXICEN/QIO1/SCK5) |
| 19 | A5/D12 | U1.78 (P502/AN118/USB_OVRCURB/QIO0/RXD5) |
| 13 | FREE/D30 | U1.44 (P304/RXD6/GTOWLO/GTIOC7A) |
| 25 | GND | C1.1, C2.2, C3.2, C4.2, C5.2, C6.2, C11.2, C12.2, R2.1, RN1.1, RN1.2 (1), RN1.3 (1) and 84 more in the pin evidence |
| 9 | GPIO0/~{CS}/D0 | U1.55 (P112/SSLA0_B/TXD2/SCK1/QSSL) |
| 8 | GPIO1/D1 | U1.7 (P406/SSIRXD0_A/SSLA3_C) |
| 7 | GPIO2/D2 | U1.6 (P405/SSITXD0_A/GTIOC1A) |
| 6 | GPIO3/D3 | U1.5 (P404/SSILRCK0_A/CTS7/RTCIC2) |
| 5 | GPIO4/D4 | U1.4 (P403/SSIBCK0_A/CTS7_RTS7/RTCIC1) |
| 4 | GPIO5/D5 | U1.3 (P402/AUDIO_CLK/CTS4/RXD7/RTCIC0) |
| 3 | GPIO6/D6 | U1.30 (P207/TXD4/SSLA2_A/QSSL) |
| 17 | RA6_SWO/TDO/PICO/D18 | U1.52 (P109/TDO/SWO/PICOA_B/TXD9), J4.4 |
| 16 | RA6_TDI/POCI/D17 | U1.53 (P110/TDI/POCIA_B/CTS2_RTS2/RXD9) |
| 18 | SCK/D19 | U1.54 (P111/RSPCKA_B/SCK2/SCK9) |
| 2 | SCL/D16 | U1.1 (P400/SCL0_A/SCK4/SCK7/AUDIO_CLK), J3.4, R7.1, U7.7 (SCL) |
| 1 | SDA/D15 | U1.2 (P401/SDA0_A/TXD7/CTS4_RTS4), J3.3, R6.1, U7.8 (SDA) |
| 15 | UART_RX/D21 | U1.24 (P408/RXD3/SCL0_B/USB_ID) |
| 14 | UART_TX/D20 | U1.23 (P409/TXD3/SDA2/USB_EXICEN) |
| 26 | VREF1 | FB2.2, C19.1, U6.5 (OUT) |
| 11 | VREG_EN | R10.1, U4.3 (EN) |
| 12 | V_BATT | C15.1, C18.2, J6.2 (+), U3.3 (VBAT), U7.2 (CELL), U7.3 (VDD), U8.3 (VIN1) |
| 10 | V_USB | R1.2, C13.1, D1.5, J1.VBUS1 (VBUS), J1.VBUS2 (VBUS), R9.2, U3.4 (VIN), U8.6 (VIN2) |
| 28 | ~{RA6M5_RESET} | R14.1, S2.3 (2), S2.4 (2), U1.38 (~{RES}), U2.8 (P0_11), J4.6 |
