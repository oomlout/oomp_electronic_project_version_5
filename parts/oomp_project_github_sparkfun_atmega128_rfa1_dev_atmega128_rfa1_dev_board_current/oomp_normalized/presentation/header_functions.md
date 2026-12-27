# ATmega128 RFA1 Dev Board · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Arduino shield

RX0 and TX0, SPI with SSN, SCL and SDA, A0 to A5 and port B and E signals reach U1. IOREF is open.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3.3V | 3.3V | C3.1, C4.1, C10.A (+), C12.1, J1.2, JP9.VCC (4), R1.2, R2.2, R3.2, U1.23 (DEVDD), U1.34 (DEVDD), U1.44 (DEVDD) and 3 more in the pin evidence |
| 5V | 3.3V | C3.1, C4.1, C10.A (+), C12.1, J1.2, JP9.VCC (4), R1.2, R2.2, R3.2, U1.23 (DEVDD), U1.34 (DEVDD), U1.44 (DEVDD) and 3 more in the pin evidence |
| A0 | A0 | U1.63 (PF0(ADC0)) |
| A1 | A1 | U1.64 (PF1(ADC1)) |
| A2 | A2 | U1.1 (PF2(ADC2/DIG2)) |
| A3 | A3 | U1.2 (PF3(ADC3/DIG4)) |
| A4 | A4 | U1.3 (PF4(ADC4/TCK)) |
| A5 | A5 | U1.4 (PF5(ADC5/TMS)) |
| AREF | AREF | U1.62 (AREF) |
| GND@0 | GND | B1.5 (GND), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.1, C10.C (-), C11.2 and 27 more in the pin evidence |
| GND@1 | GND | B1.5 (GND), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.1, C10.C (-), C11.2 and 27 more in the pin evidence |
| GND@2 | GND | B1.5 (GND), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.1, C10.C (-), C11.2 and 27 more in the pin evidence |
| D12 | MISO | J1.1, U1.39 (PB3(MISO/PDO/PCINT3)) |
| D11 | MOSI | J1.4, U1.38 (PB2(MOSI/PDI/PCINT2)) |
| D9 | PB4 | U1.40 (PB4(OC2A/PCINT4)) |
| D8 | PB5 | U1.41 (PB5(OC1A/PCINT5)) |
| D2 | PE2 | U1.48 (PE2(XCK0/AIN0)) |
| D3 | PE3 | U1.49 (PE3(OC3A/AIN1)) |
| D4 | PE4 | U1.50 (PE4(OC3B/INT4)) |
| D5 | PE5 | U1.51 (PE5(OC3C/INT5)) |
| D6 | PE6 | U1.52 (PE6(T3/INT6)) |
| D7 | PE7 | U1.53 (PE7(ICP3/INT7/CLKO)) |
| RES | RESET | C15.2, J1.5, R1.1, S1.1, U1.12 (RSTN) |
| RX | RX0 | JP9.TXO (3), U1.46 (PE0(RXD0/PCINT8)) |
| D13 | SCK | J1.3, U1.37 (PB1(SCK/PCINT1)) |
| SCL | SCL | U1.25 (PD0(SCL/INT0)) |
| SDA | SDA | U1.26 (PD1(SDA/INT1)) |
| D10 | SSN | U1.36 (PB0(SSN/PCINT0)) |
| TX | TX0 | JP9.RXI (2), U1.47 (PE1(TXD0)) |
| VIN | VCC | C13.1, C14.A (+), S2.1 (O), U2.3 (IN) |
| IOREF | unconnected-(J2-PadIOREF) | — |
| NC | unconnected-(J2-PadNC) | — |

## JP9 · FTDI serial

RX0 and TX0 reach U1 and J2. C15 couples DTR to RESET. 3.3V and ground are present. CTS is open.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/contact`

| Contact | Net | Other contacts on the net |
|---|---|---|
| VCC | 3.3V | C3.1, C4.1, C10.A (+), C12.1, J1.2, J2.3.3V, J2.5V, R1.2, R2.2, R3.2, U1.23 (DEVDD), U1.34 (DEVDD) and 4 more in the pin evidence |
| DTR | DTR | C15.1 |
| GND | GND | B1.5 (GND), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.1, C10.C (-), C11.2 and 29 more in the pin evidence |
| TXO | RX0 | J2.RX, U1.46 (PE0(RXD0/PCINT8)) |
| RXI | TX0 | J2.TX, U1.47 (PE1(TXD0)) |
| CTS | unconnected-(JP9-5-PadCTS) | — |

## J1 · AVR programming

MISO, MOSI, SCK and RESET reach U1 with 3.3V and ground.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.1, C4.1, C10.A (+), C12.1, J2.3.3V, J2.5V, JP9.VCC (4), R1.2, R2.2, R3.2, U1.23 (DEVDD), U1.34 (DEVDD) and 4 more in the pin evidence |
| 6 | GND | B1.5 (GND), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.1, C10.C (-), C11.2 and 29 more in the pin evidence |
| 1 | MISO | J2.D12, U1.39 (PB3(MISO/PDO/PCINT3)) |
| 4 | MOSI | J2.D11 (*D11), U1.38 (PB2(MOSI/PDI/PCINT2)) |
| 5 | RESET | C15.2, J2.RES, R1.1, S1.1, U1.12 (RSTN) |
| 3 | SCK | J2.D13, U1.37 (PB1(SCK/PCINT1)) |

## JP1 · Extra analog

A6 and A7 extend the analog inputs on J2.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A6 | U1.5 (PF6(ADC6/TDO)) |
| 2 | A7 | U1.6 (PF7(ADC7/TDI)) |

## JP5 · Clock and test

CLKI and TST also reach ground links SJ1 and SJ2.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | CLKI | SJ1.2, U1.33 (CLKI) |
| 2 | TST | SJ2.2, U1.11 (TST) |

## JP7 · Power input

Ground and the input to S2 share J3, JP6 and JP8. S2 can switch this feed onto VCC.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | B1.5 (GND), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.1, C10.C (-), C11.2 and 29 more in the pin evidence |
| 2 | Net-(S2-P) | J3.PWR, JP6.2, JP8.2, S2.2 (P) |

## JP2 · Port G

PG0, PG1, PG2 and PG5 connect to U1.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | PG0 | U1.14 (PG0(DIG3)) |
| 2 | PG1 | U1.15 (PG1(DIG1)) |
| 3 | PG2 | U1.16 (PG2(AMR)) |
| 4 | PG5 | U1.19 (PG5(OC0B)) |

## JP3 · Second serial

RX1 and TX1 reach U1 alongside PD4 to PD7.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | PD4 | U1.29 (PD4(ICP1)) |
| 4 | PD5 | U1.30 (PD5(XCK1)) |
| 5 | PD6 | U1.31 (PD6(T1)) |
| 6 | PD7 | U1.32 (PD7(T0)) |
| 1 | RX1 | U1.27 (PD2(RXD1/INT2)) |
| 2 | TX1 | U1.28 (PD3(TXD1/INT3)) |
