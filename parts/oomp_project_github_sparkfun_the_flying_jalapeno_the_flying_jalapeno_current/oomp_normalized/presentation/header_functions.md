# The Flying Jalapeno · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · Fixture I/O

SCL1 and SDA1 reach U5. PB1 to PB3 share JP3. Three UART pairs, A0 to A12 and V1/V2 reach the fixture.

[Highlight B67](functional_blocks.html#B67) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 45/CAPSENSE1 | R26.2, U1.39 (PL4(OC5B)) |
| 58 | 46/CAPSENSE2 | R27.2, U1.38 (PL3(OC5A)) |
| 37 | A0 | U1.97 ((ADC0)PF0) |
| 8 | A1 | U1.96 ((ADC1)PF1) |
| 38 | A2 | U1.95 ((ADC2)PF2) |
| 9 | A3 | U1.94 ((ADC3)PF3) |
| 39 | A4 | U1.93 ((ADC4/TCK)PF4) |
| 10 | A5 | U1.92 ((ADC5/TMS)PF5) |
| 40 | A6 | U1.91 ((ADC6/TDO)PF6) |
| 11 | A7 | U1.90 ((ADC7/TDI)PF7) |
| 41 | A8 | U1.89 (PK0(ADC8/PCINT16)) |
| 12 | A9 | U1.88 (PK1(ADC9/PCINT17)) |
| 42 | A10 | U1.87 (PK2(ADC10/PCINT18)) |
| 13 | A11 | U1.86 (PK3(ADC11/PCINT19)) |
| 43 | A12 | U1.85 (PK4(ADC12/PCINT20)) |
| 14 | D2 | U1.6 ((OC3B/INT4)PE4) |
| 44 | D3 | U1.7 ((OC3C/INT5)PE5) |
| 15 | D4 | U1.1 ((OC0B)PG5) |
| 45 | D5 | U1.5 ((OC3A/AIN1)PE3) |
| 16 | D6 | U1.15 (PH3(OC4A)) |
| 46 | D7 | U1.16 (PH4(OC4B)) |
| 17 | D8 | U1.17 (PH5(OC4C)) |
| 47 | D9 | U1.18 (PH6(OC2B)) |
| 18 | D10 | U1.23 ((OC2A/PCINT4)PB4) |
| 48 | D11 | U1.24 ((OC1A/PCINT5)PB5) |
| 19 | D12 | U1.25 ((OC1B/PCINT6)PB6) |
| 49 | D13 | R6.1, U1.26 ((OC0A/OC1C/PCINT7)PB7) |
| 24 | D22 | U1.78 ((AD0)PA0) |
| 54 | D23 | U1.77 ((AD1)PA1) |
| 25 | D24 | U1.76 ((AD2)PA2) |
| 55 | D25 | U1.75 ((AD3)PA3) |
| 26 | D26 | U1.74 ((AD4)PA4) |
| 56 | D27 | U1.73 ((AD5)PA5) |
| 27 | D28 | U1.72 ((AD6)PA6) |
| 57 | D29 | U1.71 ((AD7)PA7) |
| 28 | D30 | U1.60 ((A15)PC7) |
| 1 | GND | C1.1, C3.-, C4.2, C5.C (-), C6.C (-), C7.2, C8.-, C9.2, C10.C (-), C11.C (-), C12.K (-), C13.2 and 33 more in the pin evidence |
| 31 | GND | C1.1, C3.-, C4.2, C5.C (-), C6.C (-), C7.2, C8.-, C9.2, C10.C (-), C11.C (-), C12.K (-), C13.2 and 33 more in the pin evidence |
| 35 | Net-(JP4-40/FAIL) | R25.1 |
| 6 | Net-(JP4-41/PASS) | R24.1 |
| 36 | Net-(JP4-42/PT_FAIL) | R23.1 |
| 7 | Net-(JP4-43/PT_PASS) | R22.1 |
| 60 | PB0 | U1.19 ((SS/PCINT0)PB0) |
| 30 | PB1 | JP3.3, U1.20 ((SCK/PCINT1)PB1) |
| 59 | PB2 | JP3.4, U1.21 ((MOSI/PCINT2)PB2) |
| 29 | PB3 | JP3.1, U1.22 ((MISO/PCINT3)PB3) |
| 34 | RAW | C6.A (+), C11.A (+), C15.A (+), F1.2, SJ1.2, SJ3.1, SJ4.1, U2.3 (IN), U3.3 (IN), U4.3 (IN), U6.1 (IN), U6.3 (EN) |
| 4 | RAW | C6.A (+), C11.A (+), C15.A (+), F1.2, SJ1.2, SJ3.1, SJ4.1, U2.3 (IN), U3.3 (IN), U4.3 (IN), U6.1 (IN), U6.3 (EN) |
| 52 | RX1 | U1.45 ((RXD1/INT2)PD2) |
| 51 | RX2 | U1.12 (PH0(RXD2)) |
| 50 | RX3 | U1.63 (PJ0(RXD3/PCINT9)) |
| 53 | SCL1 | U5.2 (SCL1) |
| 23 | SDA1 | U5.3 (SDA1) |
| 22 | TX1 | U1.46 ((TXD1/INT3)PD3) |
| 21 | TX2 | U1.13 (PH1(TXD2)) |
| 20 | TX3 | U1.64 (PJ1(TXD3/PCINT10)) |
| 2 | V1 | C17.1, Q3.2 (D), R3.2, R5.2 |
| 32 | V1 | C17.1, Q3.2 (D), R3.2, R5.2 |
| 3 | V2 | C18.1, Q5.2 (D), R20.2, R28.2 |
| 33 | V2 | C18.1, Q5.2 (D), R20.2, R28.2 |

## JP3 · AVR programming

PB1, PB2, PB3 and RESET reach U1. The serial programming pins also reach JP4.

[Highlight B68](functional_blocks.html#B68) · Physical role `connector/header/isp`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | C1.1, C3.-, C4.2, C5.C (-), C6.C (-), C7.2, C8.-, C9.2, C10.C (-), C11.C (-), C12.K (-), C13.2 and 34 more in the pin evidence |
| 3 | PB1 | JP4.30 (52(SCK)), U1.20 ((SCK/PCINT1)PB1) |
| 4 | PB2 | JP4.59 (51(MOSI)), U1.21 ((MOSI/PCINT2)PB2) |
| 1 | PB3 | JP4.29 (50(MISO)), U1.22 ((MISO/PCINT3)PB3) |
| 5 | RESET | C2.1, R2.1, S1.3 (2), S1.4 (2), U1.30 (RESET) |
| 2 | VCC | C9.1, C10.A (+), C19.2, C21.2, C22.2, R2.2, R16.2, R17.2, R31.1, R33.2, U1.10 (VCC), U1.100 (AVCC) and 6 more in the pin evidence |

## JP2 · FTDI serial

Q1 and Q6 couple the serial pair. Check DTR and FTDI_VCC.

[Highlight B69](functional_blocks.html#B69) · Physical role `connector/header/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DTR | C2.2 |
| 4 | FTDI_VCC | Q1.1 (G), Q6.1 (G), R32.2, R37.2 |
| 5 | GND | C1.1, C3.-, C4.2, C5.C (-), C6.C (-), C7.2, C8.-, C9.2, C10.C (-), C11.C (-), C12.K (-), C13.2 and 33 more in the pin evidence |
| 6 | GND | C1.1, C3.-, C4.2, C5.C (-), C6.C (-), C7.2, C8.-, C9.2, C10.C (-), C11.C (-), C12.K (-), C13.2 and 33 more in the pin evidence |
| 3 | Net-(JP2-RXI) | Q1.2 (S), R32.1 |
| 2 | Net-(JP2-TXO) | Q6.2 (S), R37.1 |
