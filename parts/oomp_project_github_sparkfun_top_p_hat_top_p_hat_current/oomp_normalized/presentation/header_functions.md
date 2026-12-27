# Top p HAT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U1 · Pi host

SDA and SCL are shared. SCK, SDI and SDO reach J3. ADC-DAT, DAC-DAT, BCLK and DAC-LRC carry audio.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C3.2, C4.2, C5.2, C12.1, C13.1, I2C0.2, J1.2, J2.2, J3.29 (VCC), J3.31 (VCC), J3.38 (VCC), Q2.2 (S) and 8 more in the pin evidence |
| 17 | 3.3V | C3.2, C4.2, C5.2, C12.1, C13.1, I2C0.2, J1.2, J2.2, J3.29 (VCC), J3.31 (VCC), J3.38 (VCC), Q2.2 (S) and 8 more in the pin evidence |
| 2 | 5V | C6.2, C7.2, D1.1 (VDD), D2.1 (VDD), D3.1 (VDD), D4.1 (VDD), D5.1 (VDD), D6.1 (VDD), U4.21 (SPKVDD2), U4.26 (SPKVDD1) |
| 4 | 5V | C6.2, C7.2, D1.1 (VDD), D2.1 (VDD), D3.1 (VDD), D4.1 (VDD), D5.1 (VDD), D6.1 (VDD), U4.21 (SPKVDD2), U4.26 (SPKVDD1) |
| 38 | ADC-DAT | TP10.P$1 (1), U4.16 (ADCDAT) |
| 12 | BCLK | TP8.P$1 (1), U4.12 (BCLK) |
| 18 | D/C | J3.30 (D/C), TP14.P$1 (1) |
| 40 | DAC-DAT | TP11.P$1 (1), U4.14 (DACDAT) |
| 35 | DAC-LRC | TP9.P$1 (1), U4.13 (DACLRC), U4.15 (ADCLRC/GPIO) |
| 14 | GND | C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.2, C11.2, C12.2, C13.2, D1.3 (VSS) and 46 more in the pin evidence |
| 20 | GND | C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.2, C11.2, C12.2, C13.2, D1.3 (VSS) and 46 more in the pin evidence |
| 25 | GND | C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.2, C11.2, C12.2, C13.2, D1.3 (VSS) and 46 more in the pin evidence |
| 30 | GND | C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.2, C11.2, C12.2, C13.2, D1.3 (VSS) and 46 more in the pin evidence |
| 34 | GND | C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.2, C11.2, C12.2, C13.2, D1.3 (VSS) and 46 more in the pin evidence |
| 39 | GND | C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.2, C11.2, C12.2, C13.2, D1.3 (VSS) and 46 more in the pin evidence |
| 6 | GND | C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.2, C11.2, C12.2, C13.2, D1.3 (VSS) and 46 more in the pin evidence |
| 9 | GND | C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.2, C11.2, C12.2, C13.2, D1.3 (VSS) and 46 more in the pin evidence |
| 32 | LED_DATA | D1.4 (DI), TP7.P$1 (1) |
| 23 | SCK | J3.33 (SCK), TP5.P$1 (1) |
| 5 | SCL | J1.4, J2.3, R2.1, TP1.P$1 (1), U4.17 (SCL), U5.9 ((SCL/SCK/ADC4)PA4) |
| 3 | SDA | J1.3, J2.4, R3.1, TP2.P$1 (1), U4.18 (SDA), U5.7 ((TX/SDA/MOSI/ADC6)PA6) |
| 19 | SDI | J3.39 (SDI), TP3.P$1 (1) |
| 21 | SDO | J3.28 (SDO), TP4.P$1 (1) |
| 7 | unconnected-(U1-D4-Pad7) | — |
| 29 | unconnected-(U1-D5-Pad29) | — |
| 31 | unconnected-(U1-D6-Pad31) | — |
| 26 | unconnected-(U1-D7-Pad26) | — |
| 33 | unconnected-(U1-D13-Pad33) | — |
| 36 | unconnected-(U1-D16-Pad36) | — |
| 11 | unconnected-(U1-D17-Pad11) | — |
| 37 | unconnected-(U1-D26-Pad37) | — |
| 13 | unconnected-(U1-D27-Pad13) | — |
| 28 | unconnected-(U1-ID_SCL-Pad28) | — |
| 27 | unconnected-(U1-ID_SDA-Pad27) | — |
| 10 | unconnected-(U1-RX/D15-Pad10) | — |
| 8 | unconnected-(U1-TX/D14-Pad8) | — |
| 15 | ~{BKLITE} | Q2.1 (G), TP12.P$1 (1) |
| 24 | ~{CS} | J3.32 (CS), R4.1, TP6.P$1 (1) |
| 22 | ~{INT} | TP15.P$1 (1), U5.6 ((ADC7)PA7) |
| 16 | ~{RST_SCREEN} | J3.34 (RESET), TP13.P$1 (1) |
