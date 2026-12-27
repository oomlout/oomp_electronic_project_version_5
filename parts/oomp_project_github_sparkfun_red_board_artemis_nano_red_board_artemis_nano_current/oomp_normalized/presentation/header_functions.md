# Red Board Artemis Nano · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J12 · Battery leads

V_BATT and ground reach J1 and MCP73831 U2.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C5.2, C6.2, C8.2, C9.2, C12.1, C13.1, C19.1, C22.2, C23.2, D6.C, J1.1 (-), J2.11 and 53 more in the pin evidence |
| 2 | V_BATT | C6.1, D4.A, J1.2 (+), U2.3 (VBAT) |

## J14 · Ground row

All positions share ground with the module and supply circuits.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C5.2, C6.2, C8.2, C9.2, C12.1, C13.1, C19.1, C22.2, C23.2, D6.C, J1.1 (-), J2.11 and 52 more in the pin evidence |
| 2 | GND | C5.2, C6.2, C8.2, C9.2, C12.1, C13.1, C19.1, C22.2, C23.2, D6.C, J1.1 (-), J2.11 and 52 more in the pin evidence |

## J4 · Regulator enable

Ground and U3 VREG_EN with R1 to VIN.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C5.2, C6.2, C8.2, C9.2, C12.1, C13.1, C19.1, C22.2, C23.2, D6.C, J1.1 (-), J2.11 and 53 more in the pin evidence |
| 1 | VREG_EN | R1.1, U3.3 (EN) |

## J5 · Analog pair

U1 A0 and A1. A1 also reaches the J11 debug pattern.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | ~{A0} | U1.~AD13 (~{AD13(I2SBCLK/RX1})) |
| 1 | ~{A1} | J11.6 (SWO), U1.~AD33/SWO (~{AD33(SWO/32KHZ})) |

## J7 · GPIO and ADC

Break out U1 lines 4, 6, 7, 8, A2, A3 and A5.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 8 | U1.D38 ((MOSI3/RX1)D38) |
| 5 | ~{4} | U1.~D18 ((CMPIN1/SCCIO)~{D18}) |
| 3 | ~{6} | U1.~D43 ((SDA3/MISO3/RX1)~{D43}) |
| 2 | ~{7} | U1.~D42 ((SCL3/SCK3/TX1)~{D42}) |
| 7 | ~{A2} | U1.~AD11 (~{AD11(PDMDATA})) |
| 6 | ~{A3} | U1.~AD29 (~{AD29(PDMDATA})) |
| 4 | ~{A5} | U1.~AD31 (~{AD31(SCCCLK})) |

## J9 · Ground row

All positions share ground with the module and supply circuits.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C5.2, C6.2, C8.2, C9.2, C12.1, C13.1, C19.1, C22.2, C23.2, D6.C, J1.1 (-), J2.11 and 47 more in the pin evidence |
| 2 | GND | C5.2, C6.2, C8.2, C9.2, C12.1, C13.1, C19.1, C22.2, C23.2, D6.C, J1.1 (-), J2.11 and 47 more in the pin evidence |
| 3 | GND | C5.2, C6.2, C8.2, C9.2, C12.1, C13.1, C19.1, C22.2, C23.2, D6.C, J1.1 (-), J2.11 and 47 more in the pin evidence |
| 4 | GND | C5.2, C6.2, C8.2, C9.2, C12.1, C13.1, C19.1, C22.2, C23.2, D6.C, J1.1 (-), J2.11 and 47 more in the pin evidence |
| 5 | GND | C5.2, C6.2, C8.2, C9.2, C12.1, C13.1, C19.1, C22.2, C23.2, D6.C, J1.1 (-), J2.11 and 47 more in the pin evidence |
| 6 | GND | C5.2, C6.2, C8.2, C9.2, C12.1, C13.1, C19.1, C22.2, C23.2, D6.C, J1.1 (-), J2.11 and 47 more in the pin evidence |
| 7 | GND | C5.2, C6.2, C8.2, C9.2, C12.1, C13.1, C19.1, C22.2, C23.2, D6.C, J1.1 (-), J2.11 and 47 more in the pin evidence |

## J13 · Ground row

All positions share ground with the module and supply circuits.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C5.2, C6.2, C8.2, C9.2, C12.1, C13.1, C19.1, C22.2, C23.2, D6.C, J1.1 (-), J2.11 and 42 more in the pin evidence |
| 10 | GND | C5.2, C6.2, C8.2, C9.2, C12.1, C13.1, C19.1, C22.2, C23.2, D6.C, J1.1 (-), J2.11 and 42 more in the pin evidence |
| 11 | GND | C5.2, C6.2, C8.2, C9.2, C12.1, C13.1, C19.1, C22.2, C23.2, D6.C, J1.1 (-), J2.11 and 42 more in the pin evidence |
| 12 | GND | C5.2, C6.2, C8.2, C9.2, C12.1, C13.1, C19.1, C22.2, C23.2, D6.C, J1.1 (-), J2.11 and 42 more in the pin evidence |
| 2 | GND | C5.2, C6.2, C8.2, C9.2, C12.1, C13.1, C19.1, C22.2, C23.2, D6.C, J1.1 (-), J2.11 and 42 more in the pin evidence |
| 3 | GND | C5.2, C6.2, C8.2, C9.2, C12.1, C13.1, C19.1, C22.2, C23.2, D6.C, J1.1 (-), J2.11 and 42 more in the pin evidence |
| 4 | GND | C5.2, C6.2, C8.2, C9.2, C12.1, C13.1, C19.1, C22.2, C23.2, D6.C, J1.1 (-), J2.11 and 42 more in the pin evidence |
| 5 | GND | C5.2, C6.2, C8.2, C9.2, C12.1, C13.1, C19.1, C22.2, C23.2, D6.C, J1.1 (-), J2.11 and 42 more in the pin evidence |
| 6 | GND | C5.2, C6.2, C8.2, C9.2, C12.1, C13.1, C19.1, C22.2, C23.2, D6.C, J1.1 (-), J2.11 and 42 more in the pin evidence |
| 7 | GND | C5.2, C6.2, C8.2, C9.2, C12.1, C13.1, C19.1, C22.2, C23.2, D6.C, J1.1 (-), J2.11 and 42 more in the pin evidence |
| 8 | GND | C5.2, C6.2, C8.2, C9.2, C12.1, C13.1, C19.1, C22.2, C23.2, D6.C, J1.1 (-), J2.11 and 42 more in the pin evidence |
| 9 | GND | C5.2, C6.2, C8.2, C9.2, C12.1, C13.1, C19.1, C22.2, C23.2, D6.C, J1.1 (-), J2.11 and 42 more in the pin evidence |

## J2 · Nano I/O

U1 lines 9-13 and A14-16 with reset, 3.3V, VIN and ground.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | 3.3V | C9.1, C19.2, C22.1, C23.1, J11.1 (VCC), R10.2, U1.VDD@36 (VDD*2), U1.VDD@37 (VDD*2), U3.5 (OUT), C1.1, C17.1, C18.1 and 8 more in the pin evidence |
| 2 | 10 | U1.D40 ((SDA4/MISO4/RX1)D40) |
| 11 | GND | C5.2, C6.2, C8.2, C9.2, C12.1, C13.1, C19.1, C22.2, C23.2, D6.C, J1.1 (-), J4.2 and 53 more in the pin evidence |
| 12 | VIN | C8.1, D3.C, D4.C, R1.2, U3.1 (IN) |
| 1 | ~{9} | U1.~D39 ((SCL4/SCK4/TX1)~{D39}) |
| 3 | ~{11} | U1.~D5 ((SCL0/SCK0)~{D5}) |
| 4 | ~{12} | U1.D7 ((MOSI0/CLKOUT)~{D7}) |
| 5 | ~{13} | U1.~D6 ((SDA0/MISO0/I2SDAT)~{D6}) |
| 6 | ~{A14} | U1.~AD35 (~{AD35(TX1/I2SDAT/PDMCLK})) |
| 7 | ~{A15} | U1.~AD32 (~{AD32(SCCIO})) |
| 8 | ~{A16} | U1.~AD12 (~{AD12(PDMCLK/TX1})) |
| 10 | ~{RESET} | J11.10 (~{RESET}), U1.~RST (~{RST}), C20.2, C28.1, R14.1, S1.3 (2), S1.4 (2) |

## J11 · SWD programming

Access Artemis U1 via SWD clock, data and reset with 3.3V and ground. No full JTAG path established.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C9.1, C19.2, C22.1, C23.1, J2.9, R10.2, U1.VDD@36 (VDD*2), U1.VDD@37 (VDD*2), U3.5 (OUT), C1.1, C17.1, C18.1 and 8 more in the pin evidence |
| 3 | GND | C5.2, C6.2, C8.2, C9.2, C12.1, C13.1, C19.1, C22.2, C23.2, D6.C, J1.1 (-), J2.11 and 51 more in the pin evidence |
| 5 | GND | C5.2, C6.2, C8.2, C9.2, C12.1, C13.1, C19.1, C22.2, C23.2, D6.C, J1.1 (-), J2.11 and 51 more in the pin evidence |
| 9 | GND | C5.2, C6.2, C8.2, C9.2, C12.1, C13.1, C19.1, C22.2, C23.2, D6.C, J1.1 (-), J2.11 and 51 more in the pin evidence |
| 4 | SWDCK | TP1.P$1 (1), U1.SWDCK (D20(SWDCK/TX1)) |
| 2 | SWDIO | TP2.P$1 (1), U1.SWDIO (D21(SWDIO/RX1/SCCRST)) |
| 6 | ~{A1} | J5.1, U1.~AD33/SWO (~{AD33(SWO/32KHZ})) |
| 10 | ~{RESET} | J2.10, U1.~RST (~{RST}), C20.2, C28.1, R14.1, S1.3 (2), S1.4 (2) |
