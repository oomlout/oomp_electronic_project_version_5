# AVR ISP Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U1 · Programmer host

D10 drives SLV_RST. D11 to D13 carry MOSI, MISO and SCK. RX and TX cross to the target.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3.3V | 3.3V | S2.3 (S) |
| 5V | 5V | S2.1 (O) |
| A0 | A0 | — |
| A1 | A1 | — |
| A2 | A2 | — |
| A3 | A3 | — |
| A4 | A4 | — |
| A5 | A5 | — |
| AREF | AREF | — |
| D2 | D2 | — |
| D3 | D3 | — |
| D4 | D4 | — |
| D5 | D5 | — |
| D6 | D6 | — |
| D7 | D7 | R2.1 |
| D8 | D8 | R4.1 |
| D9 | D9 | R5.1 |
| GND@0 | GND | IC1.22 (AGND), IC1.4 (PD2(INT0)), IC1.8 (GND), J1.6, LED1.C, LED2.C, LED3.C, LED4.C, Q1.2, S3.1, U$9.10, U$9.4 and 2 more in the pin evidence |
| GND@1 | GND | IC1.22 (AGND), IC1.4 (PD2(INT0)), IC1.8 (GND), J1.6, LED1.C, LED2.C, LED3.C, LED4.C, Q1.2, S3.1, U$9.10, U$9.4 and 2 more in the pin evidence |
| GND@2 | GND | IC1.22 (AGND), IC1.4 (PD2(INT0)), IC1.8 (GND), J1.6, LED1.C, LED2.C, LED3.C, LED4.C, Q1.2, S3.1, U$9.10, U$9.4 and 2 more in the pin evidence |
| D12 | MISO | IC1.18 (PB4(MISO)), IC1.26 (PC3(ADC3)), J1.1, U$9.9 |
| D11 | MOSI | IC1.17 (PB3(MOSI/OC2)), IC1.25 (PC2(ADC2)), J1.4, U$9.1 |
| RES | RES | S3.3 (2), SJ1.1 |
| RX | RX | IC1.3 (PD1(TXD)) |
| D13 | SCK | IC1.19 (PB5(SCK)), IC1.27 (PC4(ADC4/SDA)), J1.3, U$9.7 |
| D10 | SLV_RST | IC1.1 (PC6(/RESET)), J1.5, R3.1, U$9.5 |
| TX | TX | IC1.2 (PD0(RXD)) |
| VIN | VIN | — |

## J1 · ISP target

MISO, MOSI, SCK and SLV_RST share the ZIF target. S2 selects VCC.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header/isp`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | IC1.22 (AGND), IC1.4 (PD2(INT0)), IC1.8 (GND), LED1.C, LED2.C, LED3.C, LED4.C, Q1.2, S3.1, U$9.10, U$9.4, U$9.6 and 4 more in the pin evidence |
| 1 | MISO | IC1.18 (PB4(MISO)), IC1.26 (PC3(ADC3)), U$9.9, U1.D12 |
| 4 | MOSI | IC1.17 (PB3(MOSI/OC2)), IC1.25 (PC2(ADC2)), U$9.1, U1.D11 (*D11) |
| 3 | SCK | IC1.19 (PB5(SCK)), IC1.27 (PC4(ADC4/SDA)), U$9.7, U1.D13 |
| 5 | SLV_RST | IC1.1 (PC6(/RESET)), R3.1, U$9.5, U1.D10 (*D10) |
| 2 | VCC | IC1.20 (AVCC), IC1.21 (AREF), IC1.28 (PC5(ADC5/SCL)), IC1.7 (VCC), R1.1, R3.2, R6.2, S2.2 (P), U$9.2 |

## U$9 · ISP target

MISO, MOSI, SCK and SLV_RST share the ZIF target. S2 selects VCC.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header/isp`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | GND | IC1.22 (AGND), IC1.4 (PD2(INT0)), IC1.8 (GND), J1.6, LED1.C, LED2.C, LED3.C, LED4.C, Q1.2, S3.1, U1.GND@0 (GND), U1.GND@1 (GND) and 1 more in the pin evidence |
| 4 | GND | IC1.22 (AGND), IC1.4 (PD2(INT0)), IC1.8 (GND), J1.6, LED1.C, LED2.C, LED3.C, LED4.C, Q1.2, S3.1, U1.GND@0 (GND), U1.GND@1 (GND) and 1 more in the pin evidence |
| 6 | GND | IC1.22 (AGND), IC1.4 (PD2(INT0)), IC1.8 (GND), J1.6, LED1.C, LED2.C, LED3.C, LED4.C, Q1.2, S3.1, U1.GND@0 (GND), U1.GND@1 (GND) and 1 more in the pin evidence |
| 8 | GND | IC1.22 (AGND), IC1.4 (PD2(INT0)), IC1.8 (GND), J1.6, LED1.C, LED2.C, LED3.C, LED4.C, Q1.2, S3.1, U1.GND@0 (GND), U1.GND@1 (GND) and 1 more in the pin evidence |
| 9 | MISO | IC1.18 (PB4(MISO)), IC1.26 (PC3(ADC3)), J1.1, U1.D12 |
| 1 | MOSI | IC1.17 (PB3(MOSI/OC2)), IC1.25 (PC2(ADC2)), J1.4, U1.D11 (*D11) |
| 3 | NC | — |
| 7 | SCK | IC1.19 (PB5(SCK)), IC1.27 (PC4(ADC4/SDA)), J1.3, U1.D13 |
| 5 | SLV_RST | IC1.1 (PC6(/RESET)), J1.5, R3.1, U1.D10 (*D10) |
| 2 | VCC | IC1.20 (AVCC), IC1.21 (AREF), IC1.28 (PC5(ADC5/SCL)), IC1.7 (VCC), J1.2, R1.1, R3.2, R6.2, S2.2 (P) |
