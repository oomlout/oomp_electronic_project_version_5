# Red Board Artemis ATP · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Paired SPI and I2C

Twenty lands expose D5-7 SPI, D39/40 I2C, AD12/13/32 plus ground and the JP16 option. I2C also reaches J4.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2A | D40/SDA | J4.3, JP23.2, U4.D40 ((SDA4/MISO4/RX1)D40) |
| 2B | D40/SDA | J4.3, JP23.2, U4.D40 ((SDA4/MISO4/RX1)D40) |
| 4A | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 55 more in the pin evidence |
| 4B | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 55 more in the pin evidence |
| 3A | N$10 | JP16.2 |
| 3B | N$10 | JP16.2 |
| 9A | ~AD12 | JP23.9, U4.~AD12 (~{AD12(PDMCLK/TX1})) |
| 9B | ~AD12 | JP23.9, U4.~AD12 (~{AD12(PDMCLK/TX1})) |
| 8A | ~AD13 | JP23.8, U4.~AD13 (~{AD13(I2SBCLK/RX1})) |
| 8B | ~AD13 | JP23.8, U4.~AD13 (~{AD13(I2SBCLK/RX1})) |
| 10A | ~AD32 | JP23.10, U4.~AD32 (~{AD32(SCCIO})) |
| 10B | ~AD32 | JP23.10, U4.~AD32 (~{AD32(SCCIO})) |
| 5A | ~D5/SCK | JP23.5, R1.1, U4.~D5 ((SCL0/SCK0)~{D5}) |
| 5B | ~D5/SCK | JP23.5, R1.1, U4.~D5 ((SCL0/SCK0)~{D5}) |
| 6A | ~D6/MISO | JP23.6, U4.~D6 ((SDA0/MISO0/I2SDAT)~{D6}) |
| 6B | ~D6/MISO | JP23.6, U4.~D6 ((SDA0/MISO0/I2SDAT)~{D6}) |
| 7A | ~D7/MOSI | JP23.7, U4.D7 ((MOSI0/CLKOUT)~{D7}) |
| 7B | ~D7/MOSI | JP23.7, U4.D7 ((MOSI0/CLKOUT)~{D7}) |
| 1A | ~D39/SCL | J4.4, JP23.1, U4.~D39 ((SCL4/SCK4/TX1)~{D39}) |
| 1B | ~D39/SCL | J4.4, JP23.1, U4.~D39 ((SCL4/SCK4/TX1)~{D39}) |

## JP23 · SPI and I2C

U4 D5-7 SPI, D39/40 shared with J4, AD12/13/32 and grounds.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | D40/SDA | J4.3, JP2.2A (2), JP2.2B (2), U4.D40 ((SDA4/MISO4/RX1)D40) |
| 3 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 55 more in the pin evidence |
| 4 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 55 more in the pin evidence |
| 9 | ~AD12 | JP2.9A (9), JP2.9B (9), U4.~AD12 (~{AD12(PDMCLK/TX1})) |
| 8 | ~AD13 | JP2.8A (8), JP2.8B (8), U4.~AD13 (~{AD13(I2SBCLK/RX1})) |
| 10 | ~AD32 | JP2.10A (10), JP2.10B (10), U4.~AD32 (~{AD32(SCCIO})) |
| 5 | ~D5/SCK | JP2.5A (5), JP2.5B (5), R1.1, U4.~D5 ((SCL0/SCK0)~{D5}) |
| 6 | ~D6/MISO | JP2.6A (6), JP2.6B (6), U4.~D6 ((SDA0/MISO0/I2SDAT)~{D6}) |
| 7 | ~D7/MOSI | JP2.7A (7), JP2.7B (7), U4.D7 ((MOSI0/CLKOUT)~{D7}) |
| 1 | ~D39/SCL | J4.4, JP2.1A (1), JP2.1B (1), U4.~D39 ((SCL4/SCK4/TX1)~{D39}) |

## J1 · Supply measurement

VDD and 3.3V also span JP12. A 3.3V trace crosses the pads. Check cut state.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C6.+, C16.1, C18.1, D4.C, JP12.1, R2.2, R12.2, R16.2, U3.5 (OUT), U5.16 (VCC) |
| 1 | VDD | C2.2, C7.1, C9.1, C19.1, E1.2 (SEL), E1.5 (VDD), J2.1 (VCC), J4.2, JP10.5A (5), JP10.5B (5), JP10.7A (7), JP10.7B (7) and 6 more in the pin evidence |

## J7 · UART0

RXI-0 and TXO-0 reach U4 and U5.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | RXI-0 | D3.C, U4.RXI-0 (~{D49(RX0/SDA5/MISO5})), U5.2 (TXO) |
| 2 | TXO-0 | D2.C, U4.TXO-0 (~{D48(TX0/SCL5/SCK5})), U5.3 (RXI) |

## JP25 · GPIO and PDM

D3, D36-38 and D44 on U4. JP21/22 can link D36/37 to E1 data and clock.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D3 | U4.D3 ((SLNCE/I2SWCLK)D3) |
| 2 | D36 | JP21.1, U4.D36 ((RX1/TRIG1/PDMDATA)D36) |
| 3 | D38 | U4.D38 ((MOSI3/RX1)D38) |
| 4 | ~D37 | JP22.1, U4.~D37 ((TX1/PDMCLK/SCCIO)~{D37}) |
| 5 | ~D44 | U4.~D44 ((MOSI4)~{D44}) |

## JP30 · Ground row

All five holes share U4 ground.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 52 more in the pin evidence |
| 2 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 52 more in the pin evidence |
| 3 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 52 more in the pin evidence |
| 4 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 52 more in the pin evidence |
| 5 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 52 more in the pin evidence |

## JP26 · UART1 and GPIO

U4 D24/25 TX/RX plus AD35, D4, D22/23 and D27/28, shared with JP11.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | ~AD35 | JP11.3, JP11.3@2 (3), U4.~AD35 (~{AD35(TX1/I2SDAT/PDMCLK})) |
| 4 | ~D4 | JP11.4, JP11.4@2 (4), U4.~D4 ((RX1/SLINT)~{D4}) |
| 5 | ~D22 | JP11.5, JP11.5@2 (5), U4.~D22 ((PDMCLK/SWO)~{D22}) |
| 6 | ~D23 | JP11.6, JP11.6@2 (6), U4.~D23 ((I2SWCLK/CMPOUT)~{D23}) |
| 2 | ~D24/TXO-1 | JP11.2, JP11.2@2 (2), U4.~D24 ((TX1/32KHZ/SWO)~{D24}) |
| 1 | ~D25/RXI-1 | JP11.1, JP11.1@2 (1), U4.~D25 ((SDA2/MISO2/RX1)~{D25}) |
| 7 | ~D27 | JP11.7, JP11.7@2 (7), U4.~D27 ((SCL2/SCK2)~{D27}) |
| 8 | ~D28 | JP11.8, JP11.8@2 (8), U4.~D28 ((MOSI2/I2SWCLK)~{D28}) |

## JP27 · Analog and SWO

U4 AD11/16/29/31/33/34 plus returns. AD33/SWO also reaches J2.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | AD16 | JP13.5, JP13.5@2 (5), U4.AD16 (AD16(TRIG0/SCCRST)) |
| 3 | AD34 | JP13.3, JP13.3@2 (3), U4.AD34 (AD34(CMPRF2/PDMDATA)) |
| 7 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 55 more in the pin evidence |
| 8 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 55 more in the pin evidence |
| 2 | ~AD11 | JP13.2, JP13.2@2 (2), U4.~AD11 (~{AD11(PDMDATA})) |
| 1 | ~AD29 | JP13.1, JP13.1@2 (1), U4.~AD29 (~{AD29(PDMDATA})) |
| 6 | ~AD31 | JP13.6, JP13.6@2 (6), U4.~AD31 (~{AD31(SCCCLK})) |
| 4 | ~AD33/SWO | J2.6 (SWO), JP13.4, JP13.4@2 (4), U4.~AD33/SWO (~{AD33(SWO/32KHZ})) |

## JP28 · I/O access

U4 D8-10, D14/15, D18/19 and D26 also appear at JP19.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | D8 | JP19.2, JP19.2@2 (2), U4.D8 ((SCL1/SCK1/TX1/SCCLK)D8) |
| 5 | D9 | JP19.4, JP19.4@2 (4), U4.D9 ((SDA1/MISO1/RX1/SCCIO)D9) |
| 6 | D10 | JP19.3, JP19.3@2 (3), U4.D10 ((MOSI1/TX1/PDMCLK)D10) |
| 8 | D14 | JP19.1, JP19.1@2 (1), U4.D14 ((ADCD1P/TX1/PDMCLK)D14) |
| 3 | D15 | JP19.6, JP19.6@2 (6), U4.D15 ((ADCD1N/RX1/PDMDATA)D15) |
| 1 | ~D18 | JP19.8, JP19.8@2 (8), U4.~D18 ((CMPIN1/SCCIO)~{D18}) |
| 2 | ~D19 | JP19.7, JP19.7@2 (7), U4.~D19 ((CMPRF0/SCCCLK/I2SBCLK)~{D19}) |
| 4 | ~D26 | JP19.5, JP19.5@2 (5), U4.~D26 ((SCCRST)~{D26}) |

## JP29 · I/O access

U4 D0-2, D17, D41-43 and D45 also appear at JP20.

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | D0 | JP20.6, JP20.6@2 (6), U4.D0 ((SLSCK/SLSCL/CLKOUT)D0) |
| 5 | D1 | JP20.5, JP20.5@2 (5), U4.D1 ((SLMOSI/SLSDA)D1) |
| 4 | D2 | JP20.4, JP20.4@2 (4), U4.D2 ((SLMISO)D2) |
| 1 | D17 | JP20.1, JP20.1@2 (1), U4.D17 ((CMPRF1/TRIG1/SCCCLK)D17) |
| 2 | D41 | JP20.2, JP20.2@2 (2), U4.D41 ((BLEIF_IRQ/SWO/I2SWCLK)D41) |
| 8 | ~D42 | JP20.8, JP20.8@2 (8), U4.~D42 ((SCL3/SCK3/TX1)~{D42}) |
| 7 | ~D43 | JP20.7, JP20.7@2 (7), U4.~D43 ((SDA3/MISO3/RX1)~{D43}) |
| 3 | ~D45 | JP20.3, JP20.3@2 (3), U4.~D45 ((SWO/I2SDAT/PDMDATA)~{D45}) |

## JP11 · Paired digital row

Artemis UART1 and AD35, D4, D22/23 and D27/28 on paired contacts.

[Highlight B40](functional_blocks.html#B40) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | ~AD35 | JP26.3, U4.~AD35 (~{AD35(TX1/I2SDAT/PDMCLK})) |
| 3@2 | ~AD35 | JP26.3, U4.~AD35 (~{AD35(TX1/I2SDAT/PDMCLK})) |
| 4 | ~D4 | JP26.4, U4.~D4 ((RX1/SLINT)~{D4}) |
| 4@2 | ~D4 | JP26.4, U4.~D4 ((RX1/SLINT)~{D4}) |
| 5 | ~D22 | JP26.5, U4.~D22 ((PDMCLK/SWO)~{D22}) |
| 5@2 | ~D22 | JP26.5, U4.~D22 ((PDMCLK/SWO)~{D22}) |
| 6 | ~D23 | JP26.6, U4.~D23 ((I2SWCLK/CMPOUT)~{D23}) |
| 6@2 | ~D23 | JP26.6, U4.~D23 ((I2SWCLK/CMPOUT)~{D23}) |
| 2 | ~D24/TXO-1 | JP26.2, U4.~D24 ((TX1/32KHZ/SWO)~{D24}) |
| 2@2 | ~D24/TXO-1 | JP26.2, U4.~D24 ((TX1/32KHZ/SWO)~{D24}) |
| 1 | ~D25/RXI-1 | JP26.1, U4.~D25 ((SDA2/MISO2/RX1)~{D25}) |
| 1@2 | ~D25/RXI-1 | JP26.1, U4.~D25 ((SDA2/MISO2/RX1)~{D25}) |
| 7 | ~D27 | JP26.7, U4.~D27 ((SCL2/SCK2)~{D27}) |
| 7@2 | ~D27 | JP26.7, U4.~D27 ((SCL2/SCK2)~{D27}) |
| 8 | ~D28 | JP26.8, U4.~D28 ((MOSI2/I2SWCLK)~{D28}) |
| 8@2 | ~D28 | JP26.8, U4.~D28 ((MOSI2/I2SWCLK)~{D28}) |

## JP13 · Paired analog row

Artemis AD11/16/29/31/33/34 with AD33 also reaching J2. Positions 7/8 grounded.

[Highlight B41](functional_blocks.html#B41) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | AD16 | JP27.5, U4.AD16 (AD16(TRIG0/SCCRST)) |
| 5@2 | AD16 | JP27.5, U4.AD16 (AD16(TRIG0/SCCRST)) |
| 3 | AD34 | JP27.3, U4.AD34 (AD34(CMPRF2/PDMDATA)) |
| 3@2 | AD34 | JP27.3, U4.AD34 (AD34(CMPRF2/PDMDATA)) |
| 7 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 53 more in the pin evidence |
| 7@2 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 53 more in the pin evidence |
| 8 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 53 more in the pin evidence |
| 8@2 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 53 more in the pin evidence |
| 2 | ~AD11 | JP27.2, U4.~AD11 (~{AD11(PDMDATA})) |
| 2@2 | ~AD11 | JP27.2, U4.~AD11 (~{AD11(PDMDATA})) |
| 1 | ~AD29 | JP27.1, U4.~AD29 (~{AD29(PDMDATA})) |
| 1@2 | ~AD29 | JP27.1, U4.~AD29 (~{AD29(PDMDATA})) |
| 6 | ~AD31 | JP27.6, U4.~AD31 (~{AD31(SCCCLK})) |
| 6@2 | ~AD31 | JP27.6, U4.~AD31 (~{AD31(SCCCLK})) |
| 4 | ~AD33/SWO | J2.6 (SWO), JP27.4, U4.~AD33/SWO (~{AD33(SWO/32KHZ})) |
| 4@2 | ~AD33/SWO | J2.6 (SWO), JP27.4, U4.~AD33/SWO (~{AD33(SWO/32KHZ})) |

## JP19 · Paired I/O

Twin lands expose U4 D8-10, D14/15, D18/19 and D26.

[Highlight B42](functional_blocks.html#B42) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | D8 | JP28.7, U4.D8 ((SCL1/SCK1/TX1/SCCLK)D8) |
| 2@2 | D8 | JP28.7, U4.D8 ((SCL1/SCK1/TX1/SCCLK)D8) |
| 4 | D9 | JP28.5, U4.D9 ((SDA1/MISO1/RX1/SCCIO)D9) |
| 4@2 | D9 | JP28.5, U4.D9 ((SDA1/MISO1/RX1/SCCIO)D9) |
| 3 | D10 | JP28.6, U4.D10 ((MOSI1/TX1/PDMCLK)D10) |
| 3@2 | D10 | JP28.6, U4.D10 ((MOSI1/TX1/PDMCLK)D10) |
| 1 | D14 | JP28.8, U4.D14 ((ADCD1P/TX1/PDMCLK)D14) |
| 1@2 | D14 | JP28.8, U4.D14 ((ADCD1P/TX1/PDMCLK)D14) |
| 6 | D15 | JP28.3, U4.D15 ((ADCD1N/RX1/PDMDATA)D15) |
| 6@2 | D15 | JP28.3, U4.D15 ((ADCD1N/RX1/PDMDATA)D15) |
| 8 | ~D18 | JP28.1, U4.~D18 ((CMPIN1/SCCIO)~{D18}) |
| 8@2 | ~D18 | JP28.1, U4.~D18 ((CMPIN1/SCCIO)~{D18}) |
| 7 | ~D19 | JP28.2, U4.~D19 ((CMPRF0/SCCCLK/I2SBCLK)~{D19}) |
| 7@2 | ~D19 | JP28.2, U4.~D19 ((CMPRF0/SCCCLK/I2SBCLK)~{D19}) |
| 5 | ~D26 | JP28.4, U4.~D26 ((SCCRST)~{D26}) |
| 5@2 | ~D26 | JP28.4, U4.~D26 ((SCCRST)~{D26}) |

## JP20 · Paired I/O

Twin lands expose U4 D0-2, D17, D41-43 and D45.

[Highlight B43](functional_blocks.html#B43) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | D0 | JP29.6, U4.D0 ((SLSCK/SLSCL/CLKOUT)D0) |
| 6@2 | D0 | JP29.6, U4.D0 ((SLSCK/SLSCL/CLKOUT)D0) |
| 5 | D1 | JP29.5, U4.D1 ((SLMOSI/SLSDA)D1) |
| 5@2 | D1 | JP29.5, U4.D1 ((SLMOSI/SLSDA)D1) |
| 4 | D2 | JP29.4, U4.D2 ((SLMISO)D2) |
| 4@2 | D2 | JP29.4, U4.D2 ((SLMISO)D2) |
| 1 | D17 | JP29.1, U4.D17 ((CMPRF1/TRIG1/SCCCLK)D17) |
| 1@2 | D17 | JP29.1, U4.D17 ((CMPRF1/TRIG1/SCCCLK)D17) |
| 2 | D41 | JP29.2, U4.D41 ((BLEIF_IRQ/SWO/I2SWCLK)D41) |
| 2@2 | D41 | JP29.2, U4.D41 ((BLEIF_IRQ/SWO/I2SWCLK)D41) |
| 8 | ~D42 | JP29.8, U4.~D42 ((SCL3/SCK3/TX1)~{D42}) |
| 8@2 | ~D42 | JP29.8, U4.~D42 ((SCL3/SCK3/TX1)~{D42}) |
| 7 | ~D43 | JP29.7, U4.~D43 ((SDA3/MISO3/RX1)~{D43}) |
| 7@2 | ~D43 | JP29.7, U4.~D43 ((SDA3/MISO3/RX1)~{D43}) |
| 3 | ~D45 | JP29.3, U4.~D45 ((SWO/I2SDAT/PDMDATA)~{D45}) |
| 3@2 | ~D45 | JP29.3, U4.~D45 ((SWO/I2SDAT/PDMDATA)~{D45}) |

## JP24 · Power and reset

VIN, VDD, 5V and reset with returns. One position open.

[Highlight B44](functional_blocks.html#B44) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 5V | C3.+, C4.1, IC3.2 (OUT), IC3.4 (OUT), JP10.4A (4), JP10.4B (4), Q1.2 (S), R4.2, R15.2, U3.1 (IN), U3.3 (EN) |
| 2 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 55 more in the pin evidence |
| 3 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 55 more in the pin evidence |
| 5 | VDD | C2.2, C7.1, C9.1, C19.1, E1.2 (SEL), E1.5 (VDD), J1.1, J2.1 (VCC), J4.2, JP10.5A (5), JP10.5B (5), JP10.7A (7) and 5 more in the pin evidence |
| 7 | VDD | C2.2, C7.1, C9.1, C19.1, E1.2 (SEL), E1.5 (VDD), J1.1, J2.1 (VCC), J4.2, JP10.5A (5), JP10.5B (5), JP10.7A (7) and 5 more in the pin evidence |
| 1 | VIN | C5.+, D1.C, IC3.3 (IN), JP10.1A (1), JP10.1B (1) |
| 8 | unconnected-(JP24-Pad8) | — |
| 6 | !RESET | C8.2, C28.1, J2.10 (~{RESET}), JP10.6A (6), JP10.6B (6), R3.1, S1.3 (2), S1.4 (2), TP3.P$1 (1), U4.~RST (~{RST}) |

## JP10 · Paired power row

Two lands per position for VIN, VDD, 5V, reset and returns. Both lands of position 8 have no assigned net.

[Highlight B45](functional_blocks.html#B45) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4A | 5V | C3.+, C4.1, IC3.2 (OUT), IC3.4 (OUT), JP24.4, Q1.2 (S), R4.2, R15.2, U3.1 (IN), U3.3 (EN) |
| 4B | 5V | C3.+, C4.1, IC3.2 (OUT), IC3.4 (OUT), JP24.4, Q1.2 (S), R4.2, R15.2, U3.1 (IN), U3.3 (EN) |
| 2A | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 53 more in the pin evidence |
| 2B | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 53 more in the pin evidence |
| 3A | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 53 more in the pin evidence |
| 3B | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 53 more in the pin evidence |
| 8A | — | — |
| 8B | — | — |
| 5A | VDD | C2.2, C7.1, C9.1, C19.1, E1.2 (SEL), E1.5 (VDD), J1.1, J2.1 (VCC), J4.2, JP12.2, JP24.5, JP24.7 and 3 more in the pin evidence |
| 5B | VDD | C2.2, C7.1, C9.1, C19.1, E1.2 (SEL), E1.5 (VDD), J1.1, J2.1 (VCC), J4.2, JP12.2, JP24.5, JP24.7 and 3 more in the pin evidence |
| 7A | VDD | C2.2, C7.1, C9.1, C19.1, E1.2 (SEL), E1.5 (VDD), J1.1, J2.1 (VCC), J4.2, JP12.2, JP24.5, JP24.7 and 3 more in the pin evidence |
| 7B | VDD | C2.2, C7.1, C9.1, C19.1, E1.2 (SEL), E1.5 (VDD), J1.1, J2.1 (VCC), J4.2, JP12.2, JP24.5, JP24.7 and 3 more in the pin evidence |
| 1A | VIN | C5.+, D1.C, IC3.3 (IN), JP24.1 |
| 1B | VIN | C5.+, D1.C, IC3.3 (IN), JP24.1 |
| 6A | !RESET | C8.2, C28.1, J2.10 (~{RESET}), JP24.6, R3.1, S1.3 (2), S1.4 (2), TP3.P$1 (1), U4.~RST (~{RST}) |
| 6B | !RESET | C8.2, C28.1, J2.10 (~{RESET}), JP24.6, R3.1, S1.3 (2), S1.4 (2), TP3.P$1 (1), U4.~RST (~{RST}) |

## J2 · SWD programming

Access Artemis U4 via SWD clock, data and reset with VDD and ground. No full JTAG path established.

[Highlight B46](functional_blocks.html#B46) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 54 more in the pin evidence |
| 5 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 54 more in the pin evidence |
| 9 | GND | BT1.2 (-), C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C11.1, C12.2, C13.1 and 54 more in the pin evidence |
| 4 | SWDCK | TP1.P$1 (1), U4.SWDCK (D20(SWDCK/TX1)) |
| 2 | SWDIO | TP2.P$1 (1), U4.SWDIO (D21(SWDIO/RX1/SCCRST)) |
| 1 | VDD | C2.2, C7.1, C9.1, C19.1, E1.2 (SEL), E1.5 (VDD), J1.1, J4.2, JP10.5A (5), JP10.5B (5), JP10.7A (7), JP10.7B (7) and 6 more in the pin evidence |
| 6 | ~AD33/SWO | JP13.4, JP13.4@2 (4), JP27.4, U4.~AD33/SWO (~{AD33(SWO/32KHZ})) |
| 10 | !RESET | C8.2, C28.1, JP10.6A (6), JP10.6B (6), JP24.6, R3.1, S1.3 (2), S1.4 (2), TP3.P$1 (1), U4.~RST (~{RST}) |
