# Artemis Thing Plus · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · Power and I2C

U3 D3-9 including A6/7 and labelled SDA1/SCL1. Separate from J6. Also EN, V_BATT and V_USB.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | EN | R3.1, U2.3 (EN) |
| 1 | V_BATT | C3.1, D2.A, J1.2 (+), U1.3 (VBAT) |
| 3 | V_USB | C2.1, D1.A, D3.A, U1.4 (VIN), J5.VBUS1 (VBUS), J5.VBUS2 (VBUS) |
| 10 | ~{D3/A6} | U3.~AD35 (~{AD35(TX1/I2SDAT/PDMCLK})) |
| 9 | ~{D4} | U3.~D4 ((RX1/SLINT)~{D4}) |
| 8 | ~{D5} | U3.~D22 ((PDMCLK/SWO)~{D22}) |
| 7 | ~{D6} | U3.~D23 ((I2SWCLK/CMPOUT)~{D23}) |
| 6 | ~{D7} | U3.~D27 ((SCL2/SCK2)~{D27}) |
| 5 | ~{D8} | U3.~D28 ((MOSI2/I2SWCLK)~{D28}) |
| 4 | ~{D9/A7} | U3.~AD32 (~{AD32(SCCIO})) |
| 12 | ~{D16/SDA1} | U3.~D43 ((SDA3/MISO3/RX1)~{D43}) |
| 11 | ~{D17/SCL1} | U3.~D42 ((SCL3/SCK3/TX1)~{D42}) |

## J4 · Thing Plus signals

U3 UART1, D2, SPI on D11-13, A0-5 and reset with 3.3V and ground. One open pad.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C5.1, C8.1, C9.1, C10.1, J2.1 (VCC), R4.2, U2.5 (OUT), U3.VDD@36 (VDD*2), U3.VDD@37 (VDD*2), C1.1, C11.1, C12.1 and 8 more in the pin evidence |
| 4 | GND | C2.2, C3.2, C4.2, C5.2, C6.1, C7.1, C8.2, C9.2, C10.2, D4.C, J1.1 (-), J2.3 (GND) and 31 more in the pin evidence |
| 3 | unconnected-(J4-Pad3) | — |
| 14 | ~{D0/RXI-1} | U3.~D25 ((SDA2/MISO2/RX1)~{D25}) |
| 15 | ~{D1/TXO-1} | U3.~D24 ((TX1/32KHZ/SWO)~{D24}) |
| 16 | ~{D2} | U3.~D44 ((MOSI4)~{D44}) |
| 12 | ~{D11/MOSI} | U3.D7 ((MOSI0/CLKOUT)~{D7}) |
| 13 | ~{D12/MISO} | U3.~D6 ((SDA0/MISO0/I2SDAT)~{D6}) |
| 11 | ~{D13/SCK} | U3.~D5 ((SCL0/SCK0)~{D5}) |
| 5 | ~{D19/A0} | J2.6 (SWO), U3.~AD33/SWO (~{AD33(SWO/32KHZ})) |
| 6 | ~{D20/A1} | U3.~AD13 (~{AD13(I2SBCLK/RX1})) |
| 7 | ~{D21/A2} | U3.~AD11 (~{AD11(PDMDATA})) |
| 8 | ~{D22/A3} | U3.~AD29 (~{AD29(PDMDATA})) |
| 9 | ~{D23/A4} | U3.~AD12 (~{AD12(PDMCLK/TX1})) |
| 10 | ~{D24/A5} | U3.~AD31 (~{AD31(SCCCLK})) |
| 1 | ~{RESET} | J2.10 (~{RESET}), U3.~RST (~{RST}), C14.2, C15.1, R11.1, S1.3 (2), S1.4 (2) |

## J2 · SWD programming

Access U3 via SWD clock, data and reset with 3.3V and ground. No full JTAG path established.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C5.1, C8.1, C9.1, C10.1, J4.2, R4.2, U2.5 (OUT), U3.VDD@36 (VDD*2), U3.VDD@37 (VDD*2), C1.1, C11.1, C12.1 and 8 more in the pin evidence |
| 3 | GND | C2.2, C3.2, C4.2, C5.2, C6.1, C7.1, C8.2, C9.2, C10.2, D4.C, J1.1 (-), J4.4 and 29 more in the pin evidence |
| 5 | GND | C2.2, C3.2, C4.2, C5.2, C6.1, C7.1, C8.2, C9.2, C10.2, D4.C, J1.1 (-), J4.4 and 29 more in the pin evidence |
| 9 | GND | C2.2, C3.2, C4.2, C5.2, C6.1, C7.1, C8.2, C9.2, C10.2, D4.C, J1.1 (-), J4.4 and 29 more in the pin evidence |
| 4 | SWDCK | TP1.P$1 (1), U3.SWDCK (D20(SWDCK/TX1)) |
| 2 | SWDIO | U3.SWDIO (D21(SWDIO/RX1/SCCRST)) |
| 6 | ~{D19/A0} | J4.5, U3.~AD33/SWO (~{AD33(SWO/32KHZ})) |
| 10 | ~{RESET} | J4.1, U3.~RST (~{RST}), C14.2, C15.1, R11.1, S1.3 (2), S1.4 (2) |
