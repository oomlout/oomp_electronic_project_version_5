# Artemis Dev Kit · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J12 · Rail access

Separate 1.8V, 3.3V and V_USB contacts plus GND. Verify source choice.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | 1.8V | C19.1, J4.7, J4.7@2 (7), J4.8, J4.8@2 (8), J7.10 (IOVDD), J8.7, J8.8, U4.5 (OUT) |
| 8 | 1.8V | C19.1, J4.7, J4.7@2 (7), J4.8, J4.8@2 (8), J7.10 (IOVDD), J8.7, J8.8, U4.5 (OUT) |
| 5 | 3.3V | C1.1, C2.1, C3.1, C5.1, C6.1, C7.1, C15.1, C16.1, C17.1, C18.1, E1.5 (VDD), J2.1 (VCC) and 27 more in the pin evidence |
| 6 | 3.3V | C1.1, C2.1, C3.1, C5.1, C6.1, C7.1, C15.1, C16.1, C17.1, C18.1, E1.5 (VDD), J2.1 (VCC) and 27 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 78 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 78 more in the pin evidence |
| 3 | V_USB | C12.1, C13.1, D6.5, J1.VBUS1 (VBUS), J1.VBUS2 (VBUS), J4.3, J4.3@2 (3), J4.4, J4.4@2 (4), J8.3, J8.4, R19.2 and 3 more in the pin evidence |
| 4 | V_USB | C12.1, C13.1, D6.5, J1.VBUS1 (VBUS), J1.VBUS2 (VBUS), J4.3, J4.3@2 (3), J4.4, J4.4@2 (4), J8.3, J8.4, R19.2 and 3 more in the pin evidence |

## J23 · Ground access

GND to U1.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 68 more in the pin evidence |
| 10 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 68 more in the pin evidence |
| 11 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 68 more in the pin evidence |
| 12 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 68 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 68 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 68 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 68 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 68 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 68 more in the pin evidence |
| 7 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 68 more in the pin evidence |
| 8 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 68 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 68 more in the pin evidence |

## J24 · Ground access

GND to U1.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 68 more in the pin evidence |
| 10 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 68 more in the pin evidence |
| 11 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 68 more in the pin evidence |
| 12 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 68 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 68 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 68 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 68 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 68 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 68 more in the pin evidence |
| 7 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 68 more in the pin evidence |
| 8 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 68 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 68 more in the pin evidence |

## J8 · Rail access

Separate 1.8V, 3.3V and V_USB contacts plus GND. Verify source choice.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | 1.8V | C19.1, J4.7, J4.7@2 (7), J4.8, J4.8@2 (8), J7.10 (IOVDD), J12.7, J12.8, U4.5 (OUT) |
| 8 | 1.8V | C19.1, J4.7, J4.7@2 (7), J4.8, J4.8@2 (8), J7.10 (IOVDD), J12.7, J12.8, U4.5 (OUT) |
| 5 | 3.3V | C1.1, C2.1, C3.1, C5.1, C6.1, C7.1, C15.1, C16.1, C17.1, C18.1, E1.5 (VDD), J2.1 (VCC) and 27 more in the pin evidence |
| 6 | 3.3V | C1.1, C2.1, C3.1, C5.1, C6.1, C7.1, C15.1, C16.1, C17.1, C18.1, E1.5 (VDD), J2.1 (VCC) and 27 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 78 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 78 more in the pin evidence |
| 3 | V_USB | C12.1, C13.1, D6.5, J1.VBUS1 (VBUS), J1.VBUS2 (VBUS), J4.3, J4.3@2 (3), J4.4, J4.4@2 (4), J12.3, J12.4, R19.2 and 3 more in the pin evidence |
| 4 | V_USB | C12.1, C13.1, D6.5, J1.VBUS1 (VBUS), J1.VBUS2 (VBUS), J4.3, J4.3@2 (3), J4.4, J4.4@2 (4), J12.3, J12.4, R19.2 and 3 more in the pin evidence |

## J4 · Rail access

Separate 1.8V, 3.3V and V_USB contacts plus GND. Verify source choice.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | 1.8V | C19.1, J7.10 (IOVDD), J8.7, J8.8, J12.7, J12.8, U4.5 (OUT) |
| 7@2 | 1.8V | C19.1, J7.10 (IOVDD), J8.7, J8.8, J12.7, J12.8, U4.5 (OUT) |
| 8 | 1.8V | C19.1, J7.10 (IOVDD), J8.7, J8.8, J12.7, J12.8, U4.5 (OUT) |
| 8@2 | 1.8V | C19.1, J7.10 (IOVDD), J8.7, J8.8, J12.7, J12.8, U4.5 (OUT) |
| 5 | 3.3V | C1.1, C2.1, C3.1, C5.1, C6.1, C7.1, C15.1, C16.1, C17.1, C18.1, E1.5 (VDD), J2.1 (VCC) and 25 more in the pin evidence |
| 5@2 | 3.3V | C1.1, C2.1, C3.1, C5.1, C6.1, C7.1, C15.1, C16.1, C17.1, C18.1, E1.5 (VDD), J2.1 (VCC) and 25 more in the pin evidence |
| 6 | 3.3V | C1.1, C2.1, C3.1, C5.1, C6.1, C7.1, C15.1, C16.1, C17.1, C18.1, E1.5 (VDD), J2.1 (VCC) and 25 more in the pin evidence |
| 6@2 | 3.3V | C1.1, C2.1, C3.1, C5.1, C6.1, C7.1, C15.1, C16.1, C17.1, C18.1, E1.5 (VDD), J2.1 (VCC) and 25 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 76 more in the pin evidence |
| 1@2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 76 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 76 more in the pin evidence |
| 2@2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 76 more in the pin evidence |
| 3 | V_USB | C12.1, C13.1, D6.5, J1.VBUS1 (VBUS), J1.VBUS2 (VBUS), J8.3, J8.4, J12.3, J12.4, R19.2, U1.6 (VREGIN), U5.1 (IN) and 1 more in the pin evidence |
| 3@2 | V_USB | C12.1, C13.1, D6.5, J1.VBUS1 (VBUS), J1.VBUS2 (VBUS), J8.3, J8.4, J12.3, J12.4, R19.2, U1.6 (VREGIN), U5.1 (IN) and 1 more in the pin evidence |
| 4 | V_USB | C12.1, C13.1, D6.5, J1.VBUS1 (VBUS), J1.VBUS2 (VBUS), J8.3, J8.4, J12.3, J12.4, R19.2, U1.6 (VREGIN), U5.1 (IN) and 1 more in the pin evidence |
| 4@2 | V_USB | C12.1, C13.1, D6.5, J1.VBUS1 (VBUS), J1.VBUS2 (VBUS), J8.3, J8.4, J12.3, J12.4, R19.2, U1.6 (VREGIN), U5.1 (IN) and 1 more in the pin evidence |

## J5 · Artemis I/O

D16, D31 and D36 to D45 are replicated on three rows.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | D16 | J22.12, J26.12, U2.AD16 (AD16(TRIG0/SCCRST)) |
| 12@2 | D16 | J22.12, J26.12, U2.AD16 (AD16(TRIG0/SCCRST)) |
| 11 | D31 | J22.11, J26.11, U2.~AD31 (~{AD31(SCCCLK})) |
| 11@2 | D31 | J22.11, J26.11, U2.~AD31 (~{AD31(SCCCLK})) |
| 6 | D36 | J22.6, J26.6, U2.D36 ((RX1/TRIG1/PDMDATA)D36) |
| 6@2 | D36 | J22.6, J26.6, U2.D36 ((RX1/TRIG1/PDMDATA)D36) |
| 4 | D37 | J22.4, J26.4, U2.~D37 ((TX1/PDMCLK/SCCIO)~{D37}) |
| 4@2 | D37 | J22.4, J26.4, U2.~D37 ((TX1/PDMCLK/SCCIO)~{D37}) |
| 5 | D38 | J22.5, J26.5, U2.D38 ((SDO3/RX1)D38) |
| 5@2 | D38 | J22.5, J26.5, U2.D38 ((SDO3/RX1)D38) |
| 1 | D39 | J22.1, J26.1, U2.~D39 ((SCL4/SCK4/TX1)~{D39}) |
| 1@2 | D39 | J22.1, J26.1, U2.~D39 ((SCL4/SCK4/TX1)~{D39}) |
| 2 | D40 | J22.2, J26.2, U2.D40 ((SDA4/SDI4/RX1)D40) |
| 2@2 | D40 | J22.2, J26.2, U2.D40 ((SDA4/SDI4/RX1)D40) |
| 10 | D41 | J22.10, J26.10, U2.D41 ((BLEIF_IRQ/SWO/I2SWCLK)D41) |
| 10@2 | D41 | J22.10, J26.10, U2.D41 ((BLEIF_IRQ/SWO/I2SWCLK)D41) |
| 7 | D42 | J22.7, J26.7, U2.~D42 ((SCL3/SCK3/TX1)~{D42}) |
| 7@2 | D42 | J22.7, J26.7, U2.~D42 ((SCL3/SCK3/TX1)~{D42}) |
| 8 | D43 | J22.8, J26.8, U2.~D43 ((SDA3/SDI3/RX1)~{D43}) |
| 8@2 | D43 | J22.8, J26.8, U2.~D43 ((SDA3/SDI3/RX1)~{D43}) |
| 3 | D44 | J22.3, J26.3, U2.~D44 ((SDO4)~{D44}) |
| 3@2 | D44 | J22.3, J26.3, U2.~D44 ((SDO4)~{D44}) |
| 9 | D45 | J22.9, J26.9, U2.~D45 ((SWO/I2SDAT/PDMDATA)~{D45}) |
| 9@2 | D45 | J22.9, J26.9, U2.~D45 ((SWO/I2SDAT/PDMDATA)~{D45}) |

## J9 · Artemis I/O

D13, D23_LED, D24 to D29 and D32 to D35 are replicated on three rows.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | D13 | J14.5, J25.5, U2.~AD13 (~{AD13(I2SBCLK/RX1})) |
| 5@2 | D13 | J14.5, J25.5, U2.~AD13 (~{AD13(I2SBCLK/RX1})) |
| 3 | D23_LED | J14.3, J25.3, R5.2, U2.~D23 ((I2SWCLK/CMPOUT)~{D23}) |
| 3@2 | D23_LED | J14.3, J25.3, R5.2, U2.~D23 ((I2SWCLK/CMPOUT)~{D23}) |
| 1 | D24 | J14.1, J25.1, U2.~D24 ((TX1/32KHZ/SWO)~{D24}) |
| 1@2 | D24 | J14.1, J25.1, U2.~D24 ((TX1/32KHZ/SWO)~{D24}) |
| 11 | D25 | J14.11, J25.11, U2.~D25 ((SDA2/SDI2/RX1)~{D25}) |
| 11@2 | D25 | J14.11, J25.11, U2.~D25 ((SDA2/SDI2/RX1)~{D25}) |
| 10 | D26 | J14.10, J25.10, U2.~D26 ((SCCRST)~{D26}) |
| 10@2 | D26 | J14.10, J25.10, U2.~D26 ((SCCRST)~{D26}) |
| 4 | D27 | J14.4, J25.4, U2.~D27 ((SCL2/SCK2)~{D27}) |
| 4@2 | D27 | J14.4, J25.4, U2.~D27 ((SCL2/SCK2)~{D27}) |
| 12 | D28 | J14.12, J25.12, U2.~D28 ((SDO2/I2SWCLK)~{D28}) |
| 12@2 | D28 | J14.12, J25.12, U2.~D28 ((SDO2/I2SWCLK)~{D28}) |
| 8 | D29 | J14.8, J25.8, U2.~AD29 (~{AD29(PDMDATA})) |
| 8@2 | D29 | J14.8, J25.8, U2.~AD29 (~{AD29(PDMDATA})) |
| 7 | D32 | J14.7, J25.7, U2.~AD32 (~{AD32(SCCIO})) |
| 7@2 | D32 | J14.7, J25.7, U2.~AD32 (~{AD32(SCCIO})) |
| 6 | D33 | J14.6, J25.6, U2.~AD33/SWO (~{AD33(SWO/32KHZ})) |
| 6@2 | D33 | J14.6, J25.6, U2.~AD33/SWO (~{AD33(SWO/32KHZ})) |
| 9 | D34 | J14.9, J25.9, U2.AD34 (AD34(CMPRF2/PDMDATA)) |
| 9@2 | D34 | J14.9, J25.9, U2.AD34 (AD34(CMPRF2/PDMDATA)) |
| 2 | D35 | J14.2, J25.2, U2.~AD35 (~{AD35(TX1/I2SDAT/PDMCLK})) |
| 2@2 | D35 | J14.2, J25.2, U2.~AD35 (~{AD35(TX1/I2SDAT/PDMCLK})) |

## J14 · Artemis I/O

D13, D23_LED, D24 to D29 and D32 to D35 are replicated on three rows.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | D13 | J9.5, J9.5@2 (5), J25.5, U2.~AD13 (~{AD13(I2SBCLK/RX1})) |
| 3 | D23_LED | J9.3, J9.3@2 (3), J25.3, R5.2, U2.~D23 ((I2SWCLK/CMPOUT)~{D23}) |
| 1 | D24 | J9.1, J9.1@2 (1), J25.1, U2.~D24 ((TX1/32KHZ/SWO)~{D24}) |
| 11 | D25 | J9.11, J9.11@2 (11), J25.11, U2.~D25 ((SDA2/SDI2/RX1)~{D25}) |
| 10 | D26 | J9.10, J9.10@2 (10), J25.10, U2.~D26 ((SCCRST)~{D26}) |
| 4 | D27 | J9.4, J9.4@2 (4), J25.4, U2.~D27 ((SCL2/SCK2)~{D27}) |
| 12 | D28 | J9.12, J9.12@2 (12), J25.12, U2.~D28 ((SDO2/I2SWCLK)~{D28}) |
| 8 | D29 | J9.8, J9.8@2 (8), J25.8, U2.~AD29 (~{AD29(PDMDATA})) |
| 7 | D32 | J9.7, J9.7@2 (7), J25.7, U2.~AD32 (~{AD32(SCCIO})) |
| 6 | D33 | J9.6, J9.6@2 (6), J25.6, U2.~AD33/SWO (~{AD33(SWO/32KHZ})) |
| 9 | D34 | J9.9, J9.9@2 (9), J25.9, U2.AD34 (AD34(CMPRF2/PDMDATA)) |
| 2 | D35 | J9.2, J9.2@2 (2), J25.2, U2.~AD35 (~{AD35(TX1/I2SDAT/PDMCLK})) |

## J22 · Artemis I/O

D16, D31 and D36 to D45 are replicated on three rows.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | D16 | J5.12, J5.12@2 (12), J26.12, U2.AD16 (AD16(TRIG0/SCCRST)) |
| 11 | D31 | J5.11, J5.11@2 (11), J26.11, U2.~AD31 (~{AD31(SCCCLK})) |
| 6 | D36 | J5.6, J5.6@2 (6), J26.6, U2.D36 ((RX1/TRIG1/PDMDATA)D36) |
| 4 | D37 | J5.4, J5.4@2 (4), J26.4, U2.~D37 ((TX1/PDMCLK/SCCIO)~{D37}) |
| 5 | D38 | J5.5, J5.5@2 (5), J26.5, U2.D38 ((SDO3/RX1)D38) |
| 1 | D39 | J5.1, J5.1@2 (1), J26.1, U2.~D39 ((SCL4/SCK4/TX1)~{D39}) |
| 2 | D40 | J5.2, J5.2@2 (2), J26.2, U2.D40 ((SDA4/SDI4/RX1)D40) |
| 10 | D41 | J5.10, J5.10@2 (10), J26.10, U2.D41 ((BLEIF_IRQ/SWO/I2SWCLK)D41) |
| 7 | D42 | J5.7, J5.7@2 (7), J26.7, U2.~D42 ((SCL3/SCK3/TX1)~{D42}) |
| 8 | D43 | J5.8, J5.8@2 (8), J26.8, U2.~D43 ((SDA3/SDI3/RX1)~{D43}) |
| 3 | D44 | J5.3, J5.3@2 (3), J26.3, U2.~D44 ((SDO4)~{D44}) |
| 9 | D45 | J5.9, J5.9@2 (9), J26.9, U2.~D45 ((SWO/I2SDAT/PDMDATA)~{D45}) |

## J25 · Artemis I/O

D13, D23_LED, D24 to D29 and D32 to D35 are replicated on three rows.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | D13 | J9.5, J9.5@2 (5), J14.5, U2.~AD13 (~{AD13(I2SBCLK/RX1})) |
| 3 | D23_LED | J9.3, J9.3@2 (3), J14.3, R5.2, U2.~D23 ((I2SWCLK/CMPOUT)~{D23}) |
| 1 | D24 | J9.1, J9.1@2 (1), J14.1, U2.~D24 ((TX1/32KHZ/SWO)~{D24}) |
| 11 | D25 | J9.11, J9.11@2 (11), J14.11, U2.~D25 ((SDA2/SDI2/RX1)~{D25}) |
| 10 | D26 | J9.10, J9.10@2 (10), J14.10, U2.~D26 ((SCCRST)~{D26}) |
| 4 | D27 | J9.4, J9.4@2 (4), J14.4, U2.~D27 ((SCL2/SCK2)~{D27}) |
| 12 | D28 | J9.12, J9.12@2 (12), J14.12, U2.~D28 ((SDO2/I2SWCLK)~{D28}) |
| 8 | D29 | J9.8, J9.8@2 (8), J14.8, U2.~AD29 (~{AD29(PDMDATA})) |
| 7 | D32 | J9.7, J9.7@2 (7), J14.7, U2.~AD32 (~{AD32(SCCIO})) |
| 6 | D33 | J9.6, J9.6@2 (6), J14.6, U2.~AD33/SWO (~{AD33(SWO/32KHZ})) |
| 9 | D34 | J9.9, J9.9@2 (9), J14.9, U2.AD34 (AD34(CMPRF2/PDMDATA)) |
| 2 | D35 | J9.2, J9.2@2 (2), J14.2, U2.~AD35 (~{AD35(TX1/I2SDAT/PDMCLK})) |

## J26 · Artemis I/O

D16, D31 and D36 to D45 are replicated on three rows.

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | D16 | J5.12, J5.12@2 (12), J22.12, U2.AD16 (AD16(TRIG0/SCCRST)) |
| 11 | D31 | J5.11, J5.11@2 (11), J22.11, U2.~AD31 (~{AD31(SCCCLK})) |
| 6 | D36 | J5.6, J5.6@2 (6), J22.6, U2.D36 ((RX1/TRIG1/PDMDATA)D36) |
| 4 | D37 | J5.4, J5.4@2 (4), J22.4, U2.~D37 ((TX1/PDMCLK/SCCIO)~{D37}) |
| 5 | D38 | J5.5, J5.5@2 (5), J22.5, U2.D38 ((SDO3/RX1)D38) |
| 1 | D39 | J5.1, J5.1@2 (1), J22.1, U2.~D39 ((SCL4/SCK4/TX1)~{D39}) |
| 2 | D40 | J5.2, J5.2@2 (2), J22.2, U2.D40 ((SDA4/SDI4/RX1)D40) |
| 10 | D41 | J5.10, J5.10@2 (10), J22.10, U2.D41 ((BLEIF_IRQ/SWO/I2SWCLK)D41) |
| 7 | D42 | J5.7, J5.7@2 (7), J22.7, U2.~D42 ((SCL3/SCK3/TX1)~{D42}) |
| 8 | D43 | J5.8, J5.8@2 (8), J22.8, U2.~D43 ((SDA3/SDI3/RX1)~{D43}) |
| 3 | D44 | J5.3, J5.3@2 (3), J22.3, U2.~D44 ((SDO4)~{D44}) |
| 9 | D45 | J5.9, J5.9@2 (9), J22.9, U2.~D45 ((SWO/I2SDAT/PDMDATA)~{D45}) |

## J2 · SWD debug

Target SWCLK, SWDIO, SWO and reset reach Artemis. Check loading by the interface.

[Highlight B40](functional_blocks.html#B40) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C2.1, C3.1, C5.1, C6.1, C7.1, C15.1, C16.1, C17.1, C18.1, E1.5 (VDD), J3.1 (VCC) and 28 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 77 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 77 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 77 more in the pin evidence |
| 4 | TGT_SWCLK | TGT_SWD_CLK0.2, U2.SWDCK (D20(SWDCK/TX1)) |
| 2 | TGT_SWDIO | U1.27 (TGT_SWDIO), U2.SWDIO (D21(SWDIO/RX1/SCCRST)) |
| 6 | TGT_SWO | U1.28 (TGT_SWO), U2.~D22 ((PDMCLK/SWO)~{D22}) |
| 10 | !TGT_RST | U1.22 (TGT_NRESET), U2.~RST (~{RST}) |

## J3 · SWD debug

Interface SWDCLK, SWDIO and reset reach DAPLink. NC5 and NC6 labels alone do not establish connectivity.

[Highlight B41](functional_blocks.html#B41) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C2.1, C3.1, C5.1, C6.1, C7.1, C15.1, C16.1, C17.1, C18.1, E1.5 (VDD), J2.1 (VCC) and 28 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 77 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 77 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.1, C11.1, C12.2 and 77 more in the pin evidence |
| 8 | INTFC_NC5 | U1.11 (NC5) |
| 6 | INTFC_NC6 | U1.12 (NC6) |
| 4 | INTFC_SWDCLK | TP2.P$1 (1), U1.10 (NC4) |
| 2 | INTFC_SWDIO | TP1.P$1 (1), U1.13 (NC7) |
| 7 | unconnected-(J3-KEY-Pad7) | — |
| 10 | !INTFC_RST | C14.1, R19.1, R20.1, U1.19 (IF_~{RESET}), U1.32 (USB_VBUS) |
