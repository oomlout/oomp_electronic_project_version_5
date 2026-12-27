# Spark Fun Artemis Global Tracker · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## !RESET0 · Reset tap

Reset reaches U7 and the debug row.

[Highlight B76](functional_blocks.html#B76) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ARTEMIS_!RESET | U4.20 (~{RESET}), C29.1, C31.2, DEBUG0.10 (~{RESET}), R26.1, S1.3, S1.4, U7.~RST (~{RST}), U8.2 (VOUT) |

## EN0 · Regulator enable

The EN contact reaches U10. Check the nearby 3V3EN link.

[Highlight B77](functional_blocks.html#B77) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | N$36 | U10.3 (EN), UNK3V3EN0.2 |

## GND0 · Common return

GND joins the Artemis supply and regulator returns.

[Highlight B78](functional_blocks.html#B78) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | B1.-, C1.2, C2.2, C4.2, C6.-, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2 and 95 more in the pin evidence |

## J13 · D37 access

Single D37 contact to U7. Supply and ground are separate.

[Highlight B79](functional_blocks.html#B79) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ARTEMIS_D37 | U7.~D37 ((TX1/PDMCLK/SCCIO)~{D37}) |

## SC1+0 · Upper capacitor

The upper positive terminal reaches LTC3225_VOUT and U3.

[Highlight B80](functional_blocks.html#B80) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | LTC3225_VOUT | C4.1, C5.+, R9.2, U2.10 (COUT), U3.6 (VCC) |

## SC1-0 · Capacitor midpoint

Both terminals reach U2 CX between the two capacitor positions.

[Highlight B81](functional_blocks.html#B81) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | N$1 | C5.-, C6.+, SC2+0.1, U2.3 (CX) |

## SC2+0 · Capacitor midpoint

Both terminals reach U2 CX between the two capacitor positions.

[Highlight B82](functional_blocks.html#B82) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | N$1 | C5.-, C6.+, SC1-0.1, U2.3 (CX) |

## SC2-0 · Lower capacitor

This negative terminal joins U2 ground.

[Highlight B83](functional_blocks.html#B83) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | B1.-, C1.2, C2.2, C4.2, C6.-, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2 and 95 more in the pin evidence |

## J4 · Input link

The two pads expose VBUS and VIN. Check fitted link and sources before joining.

[Highlight B84](functional_blocks.html#B84) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | VBUS | D8.C, D10.C, D14.C, MEAS0.1 |
| 1 | VIN | C21.1, MEAS0.2, Q3.2 (S), R22.2, U10.1 (IN), UNK3V3EN0.1 |

## J10 · Artemis I/O

AD31, AD32, D42 and D43 reach U7 on this no-pop row.

[Highlight B85](functional_blocks.html#B85) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ARTEMIS_AD31 | U7.~AD31 (~{AD31(SCCCLK})) |
| 4 | ARTEMIS_AD32 | U7.~AD32 (~{AD32(SCCIO})) |
| 2 | ARTEMIS_D42 | U7.~D42 ((SCL3/SCK3/TX1)~{D42}) |
| 3 | ARTEMIS_D43 | U7.~D43 ((SDA3/SDI3/RX1)~{D43}) |

## J11 · Artemis I/O

AD11, AD12, AD29 and D15 reach U7 on this no-pop row.

[Highlight B86](functional_blocks.html#B86) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | ARTEMIS_AD11 | U7.~AD11 (~{AD11(PDMDATA})) |
| 1 | ARTEMIS_AD12 | U7.~AD12 (~{AD12(PDMCLK/TX1})) |
| 4 | ARTEMIS_AD29 | U7.~AD29 (~{AD29(PDMDATA})) |
| 2 | ARTEMIS_D15 | U7.D15 ((ADCD1N/RX1/PDMDATA)D15) |

## SPI0 · Artemis SPI

D5 SCK, D6 MISO and D7 MOSI reach U7 alongside D4, D35 and the 3.3V supply.

[Highlight B87](functional_blocks.html#B87) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | 3.3V | C1.1, C2.1, C7.1, C12.1, C25.1, C27.1, C28.1, D7.A, D11.A, D13.A, Q2.2 (S), Q6.2 (S) and 24 more in the pin evidence |
| 6 | ARTEMIS_D4 | U7.~D4 ((RX1/SLINT)~{D4}) |
| 4 | ARTEMIS_D5_SCK | U7.~D5 ((SCL0/SCK0)~{D5}) |
| 3 | ARTEMIS_D6_MISO | U7.~D6 ((SDA0/SDI0/I2SDAT)~{D6}) |
| 2 | ARTEMIS_D7_MOSI | U7.D7 ((SDO0/CLKOUT)~{D7}) |
| 5 | ARTEMIS_D35 | U7.~AD35 (~{AD35(TX1/I2SDAT/PDMCLK})) |
| 1 | GND | B1.-, C1.2, C2.2, C4.2, C6.-, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2 and 95 more in the pin evidence |

## I2C0 · GNSS bus

D8 SCL and D9 SDA join U4. This is separate from Qwiic on D39 and D40.

[Highlight B88](functional_blocks.html#B88) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C2.1, C7.1, C12.1, C25.1, C27.1, C28.1, D7.A, D11.A, D13.A, Q2.2 (S), Q6.2 (S) and 24 more in the pin evidence |
| 4 | ARTEMIS_D8_SCL | U4.32 (SCL/CLK), U6.8 (SCL), U7.D8 ((SCL1/SCK1/TX1/SCCLK)D8) |
| 3 | ARTEMIS_D9_SDA | U4.2 (SDA/CS), U6.7 (SDA), U7.D9 ((SDA1/SDI1/RX1/SCCIO)D9) |
| 1 | GND | B1.-, C1.2, C2.2, C4.2, C6.-, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2 and 95 more in the pin evidence |

## DEBUG0 · SWD debug

SWDCK, SWDIO, D33 and reset join Artemis U7. Check 3.3V before connecting.

[Highlight B89](functional_blocks.html#B89) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C2.1, C7.1, C12.1, C25.1, C27.1, C28.1, D7.A, D11.A, D13.A, Q2.2 (S), Q6.2 (S) and 24 more in the pin evidence |
| 6 | ARTEMIS_D33 | U7.~AD33/SWO (~{AD33(SWO/32KHZ})) |
| 4 | ARTEMIS_SWDCK | U7.SWDCK (D20(SWDCK/TX1)) |
| 2 | ARTEMIS_SWDIO | U7.SWDIO (D21(SWDIO/RX1/SCCRST)) |
| 10 | ARTEMIS_!RESET | U4.20 (~{RESET}), !RESET0.1, C29.1, C31.2, R26.1, S1.3, S1.4, U7.~RST (~{RST}), U8.2 (VOUT) |
| 3 | GND | B1.-, C1.2, C2.2, C4.2, C6.-, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2 and 93 more in the pin evidence |
| 5 | GND | B1.-, C1.2, C2.2, C4.2, C6.-, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2 and 93 more in the pin evidence |
| 9 | GND | B1.-, C1.2, C2.2, C4.2, C6.-, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2 and 93 more in the pin evidence |
