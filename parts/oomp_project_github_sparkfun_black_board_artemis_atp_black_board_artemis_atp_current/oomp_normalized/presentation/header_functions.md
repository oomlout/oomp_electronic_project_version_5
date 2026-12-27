# Black Board Artemis ATP · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Paired SPI and I2C

Twenty lands expose D5-7 SPI, D39/40 I2C, AD12/13/32 plus ground and the JP16 option. I2C also reaches J4.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2A | D40/SDA | U4.D40 ((SDA4/MISO4/RX1)D40), J4.3 |
| 2B | D40/SDA | U4.D40 ((SDA4/MISO4/RX1)D40), J4.3 |
| 4A | GND | C10.2, C11.1, C12.2, C13.1, C15.-, C17.2, C18.2, J5.GND, J5.GND2 (GND), JP10.2A (2), JP10.2B (2), JP10.3A (3) and 40 more in the pin evidence |
| 4B | GND | C10.2, C11.1, C12.2, C13.1, C15.-, C17.2, C18.2, J5.GND, J5.GND2 (GND), JP10.2A (2), JP10.2B (2), JP10.3A (3) and 40 more in the pin evidence |
| 3A | N$10 | JP16.2 |
| 3B | N$10 | JP16.2 |
| 9A | ~AD12 | U4.~AD12 (~{AD12(PDMCLK/TX1})) |
| 9B | ~AD12 | U4.~AD12 (~{AD12(PDMCLK/TX1})) |
| 8A | ~AD13 | U4.~AD13 (~{AD13(I2SBCLK/RX1})) |
| 8B | ~AD13 | U4.~AD13 (~{AD13(I2SBCLK/RX1})) |
| 10A | ~AD32 | U4.~AD32 (~{AD32(SCCIO})) |
| 10B | ~AD32 | U4.~AD32 (~{AD32(SCCIO})) |
| 5A | ~D5/SCK | R1.1, U4.~D5 ((SCL0/SCK0)~{D5}) |
| 5B | ~D5/SCK | R1.1, U4.~D5 ((SCL0/SCK0)~{D5}) |
| 6A | ~D6/MISO | U4.~D6 ((SDA0/MISO0/I2SDAT)~{D6}) |
| 6B | ~D6/MISO | U4.~D6 ((SDA0/MISO0/I2SDAT)~{D6}) |
| 7A | ~D7/MOSI | U4.D7 ((MOSI0/CLKOUT)~{D7}) |
| 7B | ~D7/MOSI | U4.D7 ((MOSI0/CLKOUT)~{D7}) |
| 1A | ~D39/SCL | U4.~D39 ((SCL4/SCK4/TX1)~{D39}), J4.4 |
| 1B | ~D39/SCL | U4.~D39 ((SCL4/SCK4/TX1)~{D39}), J4.4 |

## J1 · Supply measurement

VDD and the D4/D5 cathode node span JP15. Verify the link before measuring current.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | N$3 | D4.C, D5.C, JP15.1 |
| 1 | VDD | JP10.5A (5), JP10.5B (5), JP10.7A (7), JP10.7B (7), U4.VDD@36 (VDD*2), U4.VDD@37 (VDD*2), C2.2, C7.1, C9.1, C19.1, E1.2 (SEL), E1.5 (VDD) and 4 more in the pin evidence |

## J7 · UART0

RXI-0 and TXO-0 reach U4 and U5.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | RXI-0 | D3.C, U4.RXI-0 (~{D49(RX0/SDA5/MISO5})), U5.2 (TXO) |
| 2 | TXO-0 | D2.C, U4.TXO-0 (~{D48(TX0/SCL5/SCK5})), U5.3 (RXI) |

## J6 · GPIO and PDM

D3, D36-38 and D44 on U4. JP21/22 can link D36/37 to E1 data and clock.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D3 | U4.D3 ((SLNCE/I2SWCLK)D3) |
| 2 | D36 | JP21.1, U4.D36 ((RX1/TRIG1/PDMDATA)D36) |
| 3 | D38 | U4.D38 ((MOSI3/RX1)D38) |
| 4 | ~D37 | JP22.1, U4.~D37 ((TX1/PDMCLK/SCCIO)~{D37}) |
| 5 | ~D44 | U4.~D44 ((MOSI4)~{D44}) |

## JP11 · Paired digital row

Artemis UART1 and AD35, D4, D22/23 and D27/28 on paired contacts.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3A | ~AD35 | U4.~AD35 (~{AD35(TX1/I2SDAT/PDMCLK})) |
| 3B | ~AD35 | U4.~AD35 (~{AD35(TX1/I2SDAT/PDMCLK})) |
| 4A | ~D4 | U4.~D4 ((RX1/SLINT)~{D4}) |
| 4B | ~D4 | U4.~D4 ((RX1/SLINT)~{D4}) |
| 5A | ~D22 | U4.~D22 ((PDMCLK/SWO)~{D22}) |
| 5B | ~D22 | U4.~D22 ((PDMCLK/SWO)~{D22}) |
| 6A | ~D23 | U4.~D23 ((I2SWCLK/CMPOUT)~{D23}) |
| 6B | ~D23 | U4.~D23 ((I2SWCLK/CMPOUT)~{D23}) |
| 2A | ~D24/TXO-1 | U4.~D24 ((TX1/32KHZ/SWO)~{D24}) |
| 2B | ~D24/TXO-1 | U4.~D24 ((TX1/32KHZ/SWO)~{D24}) |
| 1A | ~D25/RXI-1 | U4.~D25 ((SDA2/MISO2/RX1)~{D25}) |
| 1B | ~D25/RXI-1 | U4.~D25 ((SDA2/MISO2/RX1)~{D25}) |
| 7A | ~D27 | U4.~D27 ((SCL2/SCK2)~{D27}) |
| 7B | ~D27 | U4.~D27 ((SCL2/SCK2)~{D27}) |
| 8A | ~D28 | U4.~D28 ((MOSI2/I2SWCLK)~{D28}) |
| 8B | ~D28 | U4.~D28 ((MOSI2/I2SWCLK)~{D28}) |

## JP13 · Paired analog row

Artemis AD11/16/29/31/33/34 with AD33 also reaching J2. Positions 7/8 open.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5A | AD16 | U4.AD16 (AD16(TRIG0/SCCRST)) |
| 5B | AD16 | U4.AD16 (AD16(TRIG0/SCCRST)) |
| 3A | AD34 | U4.AD34 (AD34(CMPRF2/PDMDATA)) |
| 3B | AD34 | U4.AD34 (AD34(CMPRF2/PDMDATA)) |
| 7A | — | — |
| 7B | — | — |
| 8A | — | — |
| 8B | — | — |
| 2A | ~AD11 | U4.~AD11 (~{AD11(PDMDATA})) |
| 2B | ~AD11 | U4.~AD11 (~{AD11(PDMDATA})) |
| 1A | ~AD29 | U4.~AD29 (~{AD29(PDMDATA})) |
| 1B | ~AD29 | U4.~AD29 (~{AD29(PDMDATA})) |
| 6A | ~AD31 | U4.~AD31 (~{AD31(SCCCLK})) |
| 6B | ~AD31 | U4.~AD31 (~{AD31(SCCCLK})) |
| 4A | ~AD33/SWO | U4.~AD33/SWO (~{AD33(SWO/32KHZ})), J2.6 (SWO) |
| 4B | ~AD33/SWO | U4.~AD33/SWO (~{AD33(SWO/32KHZ})), J2.6 (SWO) |

## JP19 · Paired I/O

Twin lands expose U4 D8-10, D14/15, D18/19 and D26.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2A | D8 | U4.D8 ((SCL1/SCK1/TX1/SCCLK)D8) |
| 2B | D8 | U4.D8 ((SCL1/SCK1/TX1/SCCLK)D8) |
| 4A | D9 | U4.D9 ((SDA1/MISO1/RX1/SCCIO)D9) |
| 4B | D9 | U4.D9 ((SDA1/MISO1/RX1/SCCIO)D9) |
| 3A | D10 | U4.D10 ((MOSI1/TX1/PDMCLK)D10) |
| 3B | D10 | U4.D10 ((MOSI1/TX1/PDMCLK)D10) |
| 1A | D14 | U4.D14 ((ADCD1P/TX1/PDMCLK)D14) |
| 1B | D14 | U4.D14 ((ADCD1P/TX1/PDMCLK)D14) |
| 6A | D15 | U4.D15 ((ADCD1N/RX1/PDMDATA)D15) |
| 6B | D15 | U4.D15 ((ADCD1N/RX1/PDMDATA)D15) |
| 8A | ~D18 | U4.~D18 ((CMPIN1/SCCIO)~{D18}) |
| 8B | ~D18 | U4.~D18 ((CMPIN1/SCCIO)~{D18}) |
| 7A | ~D19 | U4.~D19 ((CMPRF0/SCCCLK/I2SBCLK)~{D19}) |
| 7B | ~D19 | U4.~D19 ((CMPRF0/SCCCLK/I2SBCLK)~{D19}) |
| 5A | ~D26 | U4.~D26 ((SCCRST)~{D26}) |
| 5B | ~D26 | U4.~D26 ((SCCRST)~{D26}) |

## JP20 · Paired I/O

Twin lands expose U4 D0-2, D17, D41-43 and D45.

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6A | D0 | U4.D0 ((SLSCK/SLSCL/CLKOUT)D0) |
| 6B | D0 | U4.D0 ((SLSCK/SLSCL/CLKOUT)D0) |
| 5A | D1 | U4.D1 ((SLMOSI/SLSDA)D1) |
| 5B | D1 | U4.D1 ((SLMOSI/SLSDA)D1) |
| 4A | D2 | U4.D2 ((SLMISO)D2) |
| 4B | D2 | U4.D2 ((SLMISO)D2) |
| 1A | D17 | U4.D17 ((CMPRF1/TRIG1/SCCCLK)D17) |
| 1B | D17 | U4.D17 ((CMPRF1/TRIG1/SCCCLK)D17) |
| 2A | D41 | U4.D41 ((BLEIF_IRQ/SWO/I2SWCLK)D41) |
| 2B | D41 | U4.D41 ((BLEIF_IRQ/SWO/I2SWCLK)D41) |
| 8A | ~D42 | U4.~D42 ((SCL3/SCK3/TX1)~{D42}) |
| 8B | ~D42 | U4.~D42 ((SCL3/SCK3/TX1)~{D42}) |
| 7A | ~D43 | U4.~D43 ((SDA3/MISO3/RX1)~{D43}) |
| 7B | ~D43 | U4.~D43 ((SDA3/MISO3/RX1)~{D43}) |
| 3A | ~D45 | U4.~D45 ((SWO/I2SDAT/PDMDATA)~{D45}) |
| 3B | ~D45 | U4.~D45 ((SWO/I2SDAT/PDMDATA)~{D45}) |

## JP10 · Paired power row

Two lands per position for VIN, VDD, 5V, reset and returns. Both lands of position 8 have no assigned net.

[Highlight B40](functional_blocks.html#B40) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4A | 5V | C3.+, C4.1, IC3.2 (OUT), IC3.4 (OUT), Q1.2 (S), R4.2, R15.2, U3.1 (IN), U3.3 (EN) |
| 4B | 5V | C3.+, C4.1, IC3.2 (OUT), IC3.4 (OUT), Q1.2 (S), R4.2, R15.2, U3.1 (IN), U3.3 (EN) |
| 2A | GND | C10.2, C11.1, C12.2, C13.1, C15.-, C17.2, C18.2, J5.GND, J5.GND2 (GND), JP2.4A (4), JP2.4B (4), JP14.GND (4) and 38 more in the pin evidence |
| 2B | GND | C10.2, C11.1, C12.2, C13.1, C15.-, C17.2, C18.2, J5.GND, J5.GND2 (GND), JP2.4A (4), JP2.4B (4), JP14.GND (4) and 38 more in the pin evidence |
| 3A | GND | C10.2, C11.1, C12.2, C13.1, C15.-, C17.2, C18.2, J5.GND, J5.GND2 (GND), JP2.4A (4), JP2.4B (4), JP14.GND (4) and 38 more in the pin evidence |
| 3B | GND | C10.2, C11.1, C12.2, C13.1, C15.-, C17.2, C18.2, J5.GND, J5.GND2 (GND), JP2.4A (4), JP2.4B (4), JP14.GND (4) and 38 more in the pin evidence |
| 8A | — | — |
| 8B | — | — |
| 5A | VDD | U4.VDD@36 (VDD*2), U4.VDD@37 (VDD*2), C2.2, C7.1, C9.1, C19.1, E1.2 (SEL), E1.5 (VDD), J1.1, J2.1 (VCC), J4.2, JP15.2 and 1 more in the pin evidence |
| 5B | VDD | U4.VDD@36 (VDD*2), U4.VDD@37 (VDD*2), C2.2, C7.1, C9.1, C19.1, E1.2 (SEL), E1.5 (VDD), J1.1, J2.1 (VCC), J4.2, JP15.2 and 1 more in the pin evidence |
| 7A | VDD | U4.VDD@36 (VDD*2), U4.VDD@37 (VDD*2), C2.2, C7.1, C9.1, C19.1, E1.2 (SEL), E1.5 (VDD), J1.1, J2.1 (VCC), J4.2, JP15.2 and 1 more in the pin evidence |
| 7B | VDD | U4.VDD@36 (VDD*2), U4.VDD@37 (VDD*2), C2.2, C7.1, C9.1, C19.1, E1.2 (SEL), E1.5 (VDD), J1.1, J2.1 (VCC), J4.2, JP15.2 and 1 more in the pin evidence |
| 1A | VIN | C5.+, D1.C, IC3.3 (IN) |
| 1B | VIN | C5.+, D1.C, IC3.3 (IN) |
| 6A | !RESET | U4.~RST (~{RST}), C8.2, C28.1, J2.10 (~{RESET}), R3.1, S1.3 (2), S1.4 (2), TP3.P$1 (1) |
| 6B | !RESET | U4.~RST (~{RST}), C8.2, C28.1, J2.10 (~{RESET}), R3.1, S1.3 (2), S1.4 (2), TP3.P$1 (1) |

## J2 · SWD programming

Access Artemis U4 via SWD clock, data and reset with VDD and ground. No full JTAG path established.

[Highlight B41](functional_blocks.html#B41) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C10.2, C11.1, C12.2, C13.1, C15.-, C17.2, C18.2, J5.GND, J5.GND2 (GND), JP2.4A (4), JP2.4B (4), JP10.2A (2) and 39 more in the pin evidence |
| 5 | GND | C10.2, C11.1, C12.2, C13.1, C15.-, C17.2, C18.2, J5.GND, J5.GND2 (GND), JP2.4A (4), JP2.4B (4), JP10.2A (2) and 39 more in the pin evidence |
| 9 | GND | C10.2, C11.1, C12.2, C13.1, C15.-, C17.2, C18.2, J5.GND, J5.GND2 (GND), JP2.4A (4), JP2.4B (4), JP10.2A (2) and 39 more in the pin evidence |
| 4 | SWDCK | U4.SWDCK (D20(SWDCK/TX1)), TP1.P$1 (1) |
| 2 | SWDIO | U4.SWDIO (D21(SWDIO/RX1/SCCRST)), TP2.P$1 (1) |
| 1 | VDD | JP10.5A (5), JP10.5B (5), JP10.7A (7), JP10.7B (7), U4.VDD@36 (VDD*2), U4.VDD@37 (VDD*2), C2.2, C7.1, C9.1, C19.1, E1.2 (SEL), E1.5 (VDD) and 4 more in the pin evidence |
| 6 | ~AD33/SWO | JP13.4A (4), JP13.4B (4), U4.~AD33/SWO (~{AD33(SWO/32KHZ})) |
| 10 | !RESET | JP10.6A (6), JP10.6B (6), U4.~RST (~{RST}), C8.2, C28.1, R3.1, S1.3 (2), S1.4 (2), TP3.P$1 (1) |
