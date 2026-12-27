# Black Board Artemis · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Paired SPI and I2C

Twenty lands expose D11-13 SPI, D14/15 I2C and D8-10 plus ground and the JP16 option. I2C also reaches J4.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2A | D14/SDA | U1.D40 ((SDA4/MISO4/RX1)D40), J4.3 |
| 2B | D14/SDA | U1.D40 ((SDA4/MISO4/RX1)D40), J4.3 |
| 4A | GND | C2.1, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1, C15.-, C17.2, C18.2, C28.2, J5.GND and 40 more in the pin evidence |
| 4B | GND | C2.1, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1, C15.-, C17.2, C18.2, C28.2, J5.GND and 40 more in the pin evidence |
| 3A | N$10 | JP16.2 |
| 3B | N$10 | JP16.2 |
| 10A | ~D8/A8 | U1.~AD32 (~{AD32(SCCIO})) |
| 10B | ~D8/A8 | U1.~AD32 (~{AD32(SCCIO})) |
| 9A | ~D9/A9 | U1.~AD12 (~{AD12(PDMCLK/TX1})) |
| 9B | ~D9/A9 | U1.~AD12 (~{AD12(PDMCLK/TX1})) |
| 8A | ~D10/A10 | U1.~AD13 (~{AD13(I2SBCLK/RX1})) |
| 8B | ~D10/A10 | U1.~AD13 (~{AD13(I2SBCLK/RX1})) |
| 7A | ~D11/MOSI | U1.D7 ((MOSI0/CLKOUT)~{D7}) |
| 7B | ~D11/MOSI | U1.D7 ((MOSI0/CLKOUT)~{D7}) |
| 6A | ~D12/MISO | U1.~D6 ((SDA0/MISO0/I2SDAT)~{D6}) |
| 6B | ~D12/MISO | U1.~D6 ((SDA0/MISO0/I2SDAT)~{D6}) |
| 5A | ~D13/SCK | R1.1, U1.~D5 ((SCL0/SCK0)~{D5}) |
| 5B | ~D13/SCK | R1.1, U1.~D5 ((SCL0/SCK0)~{D5}) |
| 1A | ~D15/SCL | U1.~D39 ((SCL4/SCK4/TX1)~{D39}), J4.4 |
| 1B | ~D15/SCL | U1.~D39 ((SCL4/SCK4/TX1)~{D39}), J4.4 |

## J1 · Supply measurement

VDD and the D4/D5 cathode node span JP15. Verify the link before measuring current.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | N$3 | D4.C, D5.C, JP15.1 |
| 1 | VDD | C2.2, C7.1, C9.1, JP10.5A (5), JP10.5B (5), JP10.7A (7), JP10.7B (7), R3.2, U1.VDD@36 (VDD*2), U1.VDD@37 (VDD*2), C19.1, E1.2 (SEL) and 4 more in the pin evidence |

## J7 · UART0

RXI-0 and TXO-0 reach U1 and U5.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | RXI-0 | D3.C, TP5.P$1 (1), U1.RXI-0 (~{D49(RX0/SDA5/MISO5})), U5.2 (TXO) |
| 2 | TXO-0 | D2.C, TP6.P$1 (1), U1.TXO-0 (~{D48(TX0/SCL5/SCK5})), U5.3 (RXI) |

## JP11 · Paired digital row

Artemis UART1 and D2/A6 and D3-7 on paired contacts.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1A | ~D0/RXI-1 | U1.~D25 ((SDA2/MISO2/RX1)~{D25}) |
| 1B | ~D0/RXI-1 | U1.~D25 ((SDA2/MISO2/RX1)~{D25}) |
| 2A | ~D1/TXO-1 | U1.~D24 ((TX1/32KHZ/SWO)~{D24}) |
| 2B | ~D1/TXO-1 | U1.~D24 ((TX1/32KHZ/SWO)~{D24}) |
| 3A | ~D2/A6 | U1.~AD35 (~{AD35(TX1/I2SDAT/PDMCLK})) |
| 3B | ~D2/A6 | U1.~AD35 (~{AD35(TX1/I2SDAT/PDMCLK})) |
| 4A | ~D3 | U1.~D4 ((RX1/SLINT)~{D4}) |
| 4B | ~D3 | U1.~D4 ((RX1/SLINT)~{D4}) |
| 5A | ~D4 | U1.~D22 ((PDMCLK/SWO)~{D22}) |
| 5B | ~D4 | U1.~D22 ((PDMCLK/SWO)~{D22}) |
| 6A | ~D5 | U1.~D23 ((I2SWCLK/CMPOUT)~{D23}) |
| 6B | ~D5 | U1.~D23 ((I2SWCLK/CMPOUT)~{D23}) |
| 7A | ~D6 | U1.~D27 ((SCL2/SCK2)~{D27}) |
| 7B | ~D6 | U1.~D27 ((SCL2/SCK2)~{D27}) |
| 8A | ~D7 | U1.~D28 ((MOSI2/I2SWCLK)~{D28}) |
| 8B | ~D7 | U1.~D28 ((MOSI2/I2SWCLK)~{D28}) |

## JP13 · Paired analog row

Artemis A0-5. A3 also reaches the debug pattern.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3A | D18/A2 | U1.AD34 (AD34(CMPRF2/PDMDATA)) |
| 3B | D18/A2 | U1.AD34 (AD34(CMPRF2/PDMDATA)) |
| 5A | D20/A4 | U1.AD16 (AD16(TRIG0/SCCRST)) |
| 5B | D20/A4 | U1.AD16 (AD16(TRIG0/SCCRST)) |
| 1A | ~D16/A0 | U1.~AD29 (~{AD29(PDMDATA})) |
| 1B | ~D16/A0 | U1.~AD29 (~{AD29(PDMDATA})) |
| 2A | ~D17/A1 | U1.~AD11 (~{AD11(PDMDATA})) |
| 2B | ~D17/A1 | U1.~AD11 (~{AD11(PDMDATA})) |
| 4A | ~D19/A3 | U1.~AD33/SWO (~{AD33(SWO/32KHZ})), J2.6 (SWO) |
| 4B | ~D19/A3 | U1.~AD33/SWO (~{AD33(SWO/32KHZ})), J2.6 (SWO) |
| 6A | ~D21/A5 | U1.~AD31 (~{AD31(SCCCLK})) |
| 6B | ~D21/A5 | U1.~AD31 (~{AD31(SCCCLK})) |

## JP10 · Paired power row

Two lands per position for VIN, VDD, 5V, reset and returns. Both lands of position 8 have no assigned net.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4A | 5V | C3.+, C4.1, IC3.2 (OUT), IC3.4 (OUT), Q1.2 (S), R4.2, R15.2, U3.1 (IN), U3.3 (EN) |
| 4B | 5V | C3.+, C4.1, IC3.2 (OUT), IC3.4 (OUT), Q1.2 (S), R4.2, R15.2, U3.1 (IN), U3.3 (EN) |
| 2A | GND | C2.1, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1, C15.-, C17.2, C18.2, C28.2, J5.GND and 38 more in the pin evidence |
| 2B | GND | C2.1, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1, C15.-, C17.2, C18.2, C28.2, J5.GND and 38 more in the pin evidence |
| 3A | GND | C2.1, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1, C15.-, C17.2, C18.2, C28.2, J5.GND and 38 more in the pin evidence |
| 3B | GND | C2.1, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1, C15.-, C17.2, C18.2, C28.2, J5.GND and 38 more in the pin evidence |
| 8A | — | — |
| 8B | — | — |
| 5A | VDD | C2.2, C7.1, C9.1, R3.2, U1.VDD@36 (VDD*2), U1.VDD@37 (VDD*2), C19.1, E1.2 (SEL), E1.5 (VDD), J1.1, J2.1 (VCC), J4.2 and 1 more in the pin evidence |
| 5B | VDD | C2.2, C7.1, C9.1, R3.2, U1.VDD@36 (VDD*2), U1.VDD@37 (VDD*2), C19.1, E1.2 (SEL), E1.5 (VDD), J1.1, J2.1 (VCC), J4.2 and 1 more in the pin evidence |
| 7A | VDD | C2.2, C7.1, C9.1, R3.2, U1.VDD@36 (VDD*2), U1.VDD@37 (VDD*2), C19.1, E1.2 (SEL), E1.5 (VDD), J1.1, J2.1 (VCC), J4.2 and 1 more in the pin evidence |
| 7B | VDD | C2.2, C7.1, C9.1, R3.2, U1.VDD@36 (VDD*2), U1.VDD@37 (VDD*2), C19.1, E1.2 (SEL), E1.5 (VDD), J1.1, J2.1 (VCC), J4.2 and 1 more in the pin evidence |
| 1A | VIN | C5.+, D1.C, IC3.3 (IN) |
| 1B | VIN | C5.+, D1.C, IC3.3 (IN) |
| 6A | !RESET | C8.2, C28.1, R3.1, S1.3 (2), S1.4 (2), U1.~RST (~{RST}), J2.10 (~{RESET}), TP3.P$1 (1) |
| 6B | !RESET | C8.2, C28.1, R3.1, S1.3 (2), S1.4 (2), U1.~RST (~{RST}), J2.10 (~{RESET}), TP3.P$1 (1) |

## J2 · SWD programming

Access Artemis U1 via SWD clock, data and reset with VDD and ground. No full JTAG path established.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C2.1, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1, C15.-, C17.2, C18.2, C28.2, J5.GND and 39 more in the pin evidence |
| 5 | GND | C2.1, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1, C15.-, C17.2, C18.2, C28.2, J5.GND and 39 more in the pin evidence |
| 9 | GND | C2.1, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1, C15.-, C17.2, C18.2, C28.2, J5.GND and 39 more in the pin evidence |
| 4 | SWDCK | U1.SWDCK (D20(SWDCK/TX1)), TP1.P$1 (1) |
| 2 | SWDIO | U1.SWDIO (D21(SWDIO/RX1/SCCRST)), TP2.P$1 (1) |
| 1 | VDD | C2.2, C7.1, C9.1, JP10.5A (5), JP10.5B (5), JP10.7A (7), JP10.7B (7), R3.2, U1.VDD@36 (VDD*2), U1.VDD@37 (VDD*2), C19.1, E1.2 (SEL) and 4 more in the pin evidence |
| 6 | ~D19/A3 | JP13.4A (4), JP13.4B (4), U1.~AD33/SWO (~{AD33(SWO/32KHZ})) |
| 10 | !RESET | C8.2, C28.1, JP10.6A (6), JP10.6B (6), R3.1, S1.3 (2), S1.4 (2), U1.~RST (~{RST}), TP3.P$1 (1) |
