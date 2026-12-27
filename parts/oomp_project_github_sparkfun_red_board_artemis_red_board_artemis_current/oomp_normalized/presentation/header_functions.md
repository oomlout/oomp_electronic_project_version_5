# Red Board Artemis · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP12 · Upper digital

SCK, MISO and MOSI share the row with digital I/O and D14/SDA and D15/SCL.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | D14/SDA | J4.3, JP2.2A (2), JP2.2B (2), U1.D40 ((SDA4/MISO4/RX1)D40) |
| 3 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 44 more in the pin evidence |
| 4 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 44 more in the pin evidence |
| 10 | ~D8/A8 | JP2.10A (10), JP2.10B (10), U1.~AD32 (~{AD32(SCCIO})) |
| 9 | ~D9/A9 | JP2.9A (9), JP2.9B (9), U1.~AD12 (~{AD12(PDMCLK/TX1})) |
| 8 | ~D10/A10 | JP2.8A (8), JP2.8B (8), U1.~AD13 (~{AD13(I2SBCLK/RX1})) |
| 7 | ~D11/MOSI | JP2.7A (7), JP2.7B (7), U1.D7 ((MOSI0/CLKOUT)~{D7}) |
| 6 | ~D12/MISO | JP2.6A (6), JP2.6B (6), U1.~D6 ((SDA0/MISO0/I2SDAT)~{D6}) |
| 5 | ~D13/SCK | JP2.5A (5), JP2.5B (5), R1.1, U1.~D5 ((SCL0/SCK0)~{D5}) |
| 1 | ~D15/SCL | J4.4, JP2.1A (1), JP2.1B (1), U1.~D39 ((SCL4/SCK4/TX1)~{D39}) |

## J1 · Rail link

3.3V and VDD are separate contacts.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C6.+, C16.1, C18.1, D4.C, JP17.1, R2.2, R12.2, R16.2, U3.5 (OUT), U5.16 (VCC) |
| 1 | VDD | C2.2, C7.1, C9.1, C19.1, E1.2 (SEL), E1.5 (VDD), J2.1 (VCC), J4.2, JP10.5, JP10.5@2 (5), JP10.7, JP10.7@2 (7) and 6 more in the pin evidence |

## J7 · Serial 0

RXI-0 and TXO-0 reach U1.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | RXI-0 | D3.C, TP5.P$1 (1), U1.RXI-0 (~{D49(RX0/SDA5/MISO5})), U5.2 (TXO) |
| 2 | TXO-0 | D2.C, TP6.P$1 (1), U1.TXO-0 (~{D48(TX0/SCL5/SCK5})), U5.3 (RXI) |

## JP19 · Lower digital

D0/RXI-1 and D1/TXO-1 with digital lines 2 to 7.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~D0/RXI-1 | JP11.1, JP11.1@2 (1), U1.~D25 ((SDA2/MISO2/RX1)~{D25}) |
| 2 | ~D1/TXO-1 | JP11.2, JP11.2@2 (2), U1.~D24 ((TX1/32KHZ/SWO)~{D24}) |
| 3 | ~D2/A6 | JP11.3, JP11.3@2 (3), U1.~AD35 (~{AD35(TX1/I2SDAT/PDMCLK})) |
| 4 | ~D3 | JP11.4, JP11.4@2 (4), U1.~D4 ((RX1/SLINT)~{D4}) |
| 5 | ~D4 | JP11.5, JP11.5@2 (5), U1.~D22 ((PDMCLK/SWO)~{D22}) |
| 6 | ~D5 | JP11.6, JP11.6@2 (6), U1.~D23 ((I2SWCLK/CMPOUT)~{D23}) |
| 7 | ~D6 | JP11.7, JP11.7@2 (7), U1.~D27 ((SCL2/SCK2)~{D27}) |
| 8 | ~D7 | JP11.8, JP11.8@2 (8), U1.~D28 ((MOSI2/I2SWCLK)~{D28}) |

## JP10 · Shield rails

VIN, 5V, VDD, reset and ground.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 5V | C3.+, C4.1, IC3.2 (OUT), IC3.4 (OUT), JP15.4, Q1.2 (S), R4.2, R15.2, U3.1 (IN), U3.3 (EN) |
| 4@2 | 5V | C3.+, C4.1, IC3.2 (OUT), IC3.4 (OUT), JP15.4, Q1.2 (S), R4.2, R15.2, U3.1 (IN), U3.3 (EN) |
| 2 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 42 more in the pin evidence |
| 2@2 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 42 more in the pin evidence |
| 3 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 42 more in the pin evidence |
| 3@2 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 42 more in the pin evidence |
| 8 | — | — |
| 8@2 | — | — |
| 5 | VDD | C2.2, C7.1, C9.1, C19.1, E1.2 (SEL), E1.5 (VDD), J1.1, J2.1 (VCC), J4.2, JP15.5, JP15.7, JP17.2 and 3 more in the pin evidence |
| 5@2 | VDD | C2.2, C7.1, C9.1, C19.1, E1.2 (SEL), E1.5 (VDD), J1.1, J2.1 (VCC), J4.2, JP15.5, JP15.7, JP17.2 and 3 more in the pin evidence |
| 7 | VDD | C2.2, C7.1, C9.1, C19.1, E1.2 (SEL), E1.5 (VDD), J1.1, J2.1 (VCC), J4.2, JP15.5, JP15.7, JP17.2 and 3 more in the pin evidence |
| 7@2 | VDD | C2.2, C7.1, C9.1, C19.1, E1.2 (SEL), E1.5 (VDD), J1.1, J2.1 (VCC), J4.2, JP15.5, JP15.7, JP17.2 and 3 more in the pin evidence |
| 1 | VIN | C5.+, D1.C, IC3.3 (IN), JP15.1 |
| 1@2 | VIN | C5.+, D1.C, IC3.3 (IN), JP15.1 |
| 6 | !RESET | C8.2, C28.1, J2.10 (~{RESET}), JP15.6, R3.1, S1.3 (2), S1.4 (2), TP3.P$1 (1), U1.~RST (~{RST}) |
| 6@2 | !RESET | C8.2, C28.1, J2.10 (~{RESET}), JP15.6, R3.1, S1.3 (2), S1.4 (2), TP3.P$1 (1), U1.~RST (~{RST}) |

## J2 · SWD debug

SWDCK, SWDIO and reset reach U1 with VDD and ground. D19/A3 is also exposed.

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 43 more in the pin evidence |
| 5 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 43 more in the pin evidence |
| 9 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 43 more in the pin evidence |
| 4 | SWDCK | TP1.P$1 (1), U1.SWDCK (D20(SWDCK/TX1)) |
| 2 | SWDIO | TP2.P$1 (1), U1.SWDIO (D21(SWDIO/RX1/SCCRST)) |
| 1 | VDD | C2.2, C7.1, C9.1, C19.1, E1.2 (SEL), E1.5 (VDD), J1.1, J4.2, JP10.5, JP10.5@2 (5), JP10.7, JP10.7@2 (7) and 6 more in the pin evidence |
| 6 | ~D19/A3 | JP13.4A (4), JP13.4B (4), JP18.4, U1.~AD33/SWO (~{AD33(SWO/32KHZ})) |
| 10 | !RESET | C8.2, C28.1, JP10.6, JP10.6@2 (6), JP15.6, R3.1, S1.3 (2), S1.4 (2), TP3.P$1 (1), U1.~RST (~{RST}) |

## JP11 · Lower digital

D0/RXI-1 and D1/TXO-1 with digital lines 2 to 7.

[Highlight B40](functional_blocks.html#B40) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~D0/RXI-1 | JP19.1, U1.~D25 ((SDA2/MISO2/RX1)~{D25}) |
| 1@2 | ~D0/RXI-1 | JP19.1, U1.~D25 ((SDA2/MISO2/RX1)~{D25}) |
| 2 | ~D1/TXO-1 | JP19.2, U1.~D24 ((TX1/32KHZ/SWO)~{D24}) |
| 2@2 | ~D1/TXO-1 | JP19.2, U1.~D24 ((TX1/32KHZ/SWO)~{D24}) |
| 3 | ~D2/A6 | JP19.3, U1.~AD35 (~{AD35(TX1/I2SDAT/PDMCLK})) |
| 3@2 | ~D2/A6 | JP19.3, U1.~AD35 (~{AD35(TX1/I2SDAT/PDMCLK})) |
| 4 | ~D3 | JP19.4, U1.~D4 ((RX1/SLINT)~{D4}) |
| 4@2 | ~D3 | JP19.4, U1.~D4 ((RX1/SLINT)~{D4}) |
| 5 | ~D4 | JP19.5, U1.~D22 ((PDMCLK/SWO)~{D22}) |
| 5@2 | ~D4 | JP19.5, U1.~D22 ((PDMCLK/SWO)~{D22}) |
| 6 | ~D5 | JP19.6, U1.~D23 ((I2SWCLK/CMPOUT)~{D23}) |
| 6@2 | ~D5 | JP19.6, U1.~D23 ((I2SWCLK/CMPOUT)~{D23}) |
| 7 | ~D6 | JP19.7, U1.~D27 ((SCL2/SCK2)~{D27}) |
| 7@2 | ~D6 | JP19.7, U1.~D27 ((SCL2/SCK2)~{D27}) |
| 8 | ~D7 | JP19.8, U1.~D28 ((MOSI2/I2SWCLK)~{D28}) |
| 8@2 | ~D7 | JP19.8, U1.~D28 ((MOSI2/I2SWCLK)~{D28}) |

## JP18 · Analog inputs

A0 to A5 are separate from D14/SDA and D15/SCL.

[Highlight B41](functional_blocks.html#B41) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D18/A2 | JP13.3A (3), JP13.3B (3), U1.AD34 (AD34(CMPRF2/PDMDATA)) |
| 5 | D20/A4 | JP13.5A (5), JP13.5B (5), U1.AD16 (AD16(TRIG0/SCCRST)) |
| 1 | ~D16/A0 | JP13.1A (1), JP13.1B (1), U1.~AD29 (~{AD29(PDMDATA})) |
| 2 | ~D17/A1 | JP13.2A (2), JP13.2B (2), U1.~AD11 (~{AD11(PDMDATA})) |
| 4 | ~D19/A3 | J2.6 (SWO), JP13.4A (4), JP13.4B (4), U1.~AD33/SWO (~{AD33(SWO/32KHZ})) |
| 6 | ~D21/A5 | JP13.6A (6), JP13.6B (6), U1.~AD31 (~{AD31(SCCCLK})) |

## JP13 · Analog inputs

A0 to A5 are separate from D14/SDA and D15/SCL.

[Highlight B42](functional_blocks.html#B42) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3A | D18/A2 | JP18.3, U1.AD34 (AD34(CMPRF2/PDMDATA)) |
| 3B | D18/A2 | JP18.3, U1.AD34 (AD34(CMPRF2/PDMDATA)) |
| 5A | D20/A4 | JP18.5, U1.AD16 (AD16(TRIG0/SCCRST)) |
| 5B | D20/A4 | JP18.5, U1.AD16 (AD16(TRIG0/SCCRST)) |
| 1A | ~D16/A0 | JP18.1, U1.~AD29 (~{AD29(PDMDATA})) |
| 1B | ~D16/A0 | JP18.1, U1.~AD29 (~{AD29(PDMDATA})) |
| 2A | ~D17/A1 | JP18.2, U1.~AD11 (~{AD11(PDMDATA})) |
| 2B | ~D17/A1 | JP18.2, U1.~AD11 (~{AD11(PDMDATA})) |
| 4A | ~D19/A3 | J2.6 (SWO), JP18.4, U1.~AD33/SWO (~{AD33(SWO/32KHZ})) |
| 4B | ~D19/A3 | J2.6 (SWO), JP18.4, U1.~AD33/SWO (~{AD33(SWO/32KHZ})) |
| 6A | ~D21/A5 | JP18.6, U1.~AD31 (~{AD31(SCCCLK})) |
| 6B | ~D21/A5 | JP18.6, U1.~AD31 (~{AD31(SCCCLK})) |

## JP15 · Shield rails

VIN, 5V, VDD, reset and ground.

[Highlight B43](functional_blocks.html#B43) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 5V | C3.+, C4.1, IC3.2 (OUT), IC3.4 (OUT), JP10.4, JP10.4@2 (4), Q1.2 (S), R4.2, R15.2, U3.1 (IN), U3.3 (EN) |
| 2 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 44 more in the pin evidence |
| 3 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 44 more in the pin evidence |
| 5 | VDD | C2.2, C7.1, C9.1, C19.1, E1.2 (SEL), E1.5 (VDD), J1.1, J2.1 (VCC), J4.2, JP10.5, JP10.5@2 (5), JP10.7 and 5 more in the pin evidence |
| 7 | VDD | C2.2, C7.1, C9.1, C19.1, E1.2 (SEL), E1.5 (VDD), J1.1, J2.1 (VCC), J4.2, JP10.5, JP10.5@2 (5), JP10.7 and 5 more in the pin evidence |
| 1 | VIN | C5.+, D1.C, IC3.3 (IN), JP10.1, JP10.1@2 (1) |
| 8 | unconnected-(JP15-Pad8) | — |
| 6 | !RESET | C8.2, C28.1, J2.10 (~{RESET}), JP10.6, JP10.6@2 (6), R3.1, S1.3 (2), S1.4 (2), TP3.P$1 (1), U1.~RST (~{RST}) |

## JP2 · Upper digital

SCK, MISO and MOSI share the row with digital I/O and D14/SDA and D15/SCL. JP16 links the reference contact to ground.

[Highlight B44](functional_blocks.html#B44) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2A | D14/SDA | J4.3, JP12.2, U1.D40 ((SDA4/MISO4/RX1)D40) |
| 2B | D14/SDA | J4.3, JP12.2, U1.D40 ((SDA4/MISO4/RX1)D40) |
| 4A | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 44 more in the pin evidence |
| 4B | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 44 more in the pin evidence |
| 3A | N$10 | JP16.2 |
| 3B | N$10 | JP16.2 |
| 10A | ~D8/A8 | JP12.10, U1.~AD32 (~{AD32(SCCIO})) |
| 10B | ~D8/A8 | JP12.10, U1.~AD32 (~{AD32(SCCIO})) |
| 9A | ~D9/A9 | JP12.9, U1.~AD12 (~{AD12(PDMCLK/TX1})) |
| 9B | ~D9/A9 | JP12.9, U1.~AD12 (~{AD12(PDMCLK/TX1})) |
| 8A | ~D10/A10 | JP12.8, U1.~AD13 (~{AD13(I2SBCLK/RX1})) |
| 8B | ~D10/A10 | JP12.8, U1.~AD13 (~{AD13(I2SBCLK/RX1})) |
| 7A | ~D11/MOSI | JP12.7, U1.D7 ((MOSI0/CLKOUT)~{D7}) |
| 7B | ~D11/MOSI | JP12.7, U1.D7 ((MOSI0/CLKOUT)~{D7}) |
| 6A | ~D12/MISO | JP12.6, U1.~D6 ((SDA0/MISO0/I2SDAT)~{D6}) |
| 6B | ~D12/MISO | JP12.6, U1.~D6 ((SDA0/MISO0/I2SDAT)~{D6}) |
| 5A | ~D13/SCK | JP12.5, R1.1, U1.~D5 ((SCL0/SCK0)~{D5}) |
| 5B | ~D13/SCK | JP12.5, R1.1, U1.~D5 ((SCL0/SCK0)~{D5}) |
| 1A | ~D15/SCL | J4.4, JP12.1, U1.~D39 ((SCL4/SCK4/TX1)~{D39}) |
| 1B | ~D15/SCL | J4.4, JP12.1, U1.~D39 ((SCL4/SCK4/TX1)~{D39}) |
