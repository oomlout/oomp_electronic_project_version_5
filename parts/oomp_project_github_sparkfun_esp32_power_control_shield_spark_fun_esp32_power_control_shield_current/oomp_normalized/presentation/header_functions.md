# Spark Fun ESP32 Power Control Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## B1 · ESP32 Thing host

CTRL_1 to CTRL_6 reach U1 to U3. FB2, FB4 and FB6 return monitor signals. Check D1 and supply levels.

[Highlight B43](functional_blocks.html#B43) · Physical role `connector/header/esp32`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 36 | 3.3V | C10.1, C11.1, IC1.8 (P$V+), IC2.8 (P$V+), JP1.1, R1.2, R2.2, R3.2, U1.P$10 (EN), U1.P$16 (~{D2}), U2.P$10 (EN), U2.P$16 (~{D2}) and 2 more in the pin evidence |
| 39 | 5V | C18.1, J3.1, JP5.2, U4.VOUT (OUT) |
| 12 | CTRL_1 | U1.P$1 (IN2) |
| 28 | CTRL_2 | U1.P$2 (IN1) |
| 27 | CTRL_3 | U2.P$1 (IN2) |
| 15 | CTRL_4 | U2.P$2 (IN1) |
| 16 | CTRL_5 | U3.P$1 (IN2) |
| 26 | CTRL_6 | U3.P$2 (IN1) |
| 29 | D1 | R13.2, U1.P$26 (D1), U2.P$26 (D1), U3.P$26 (D1) |
| 14 | FB2 | IC1.7 (OUT), JP2.2, R10.P$2 (2) |
| 17 | FB4 | IC1.1 (OUT), JP3.2, R11.P$2 (2) |
| 20 | FB6 | IC2.1 (OUT), JP4.2, R12.P$2 (2) |
| 1 | GND | C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2 (-) and 47 more in the pin evidence |
| 21 | GND | C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2 (-) and 47 more in the pin evidence |
| 37 | GND | C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2 (-) and 47 more in the pin evidence |
| 4 | GND | C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2 (-) and 47 more in the pin evidence |
| 40 | GND | C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2 (-) and 47 more in the pin evidence |
| 32 | unconnected-(B1-0-Pad32) | — |
| 31 | unconnected-(B1-2-Pad31) | — |
| 5 | unconnected-(B1-3V3-Pad5) | — |
| 33 | unconnected-(B1-4-Pad33) | — |
| 8 | unconnected-(B1-12-Pad8) | — |
| 7 | unconnected-(B1-13-Pad7) | — |
| 9 | unconnected-(B1-14-Pad9) | — |
| 30 | unconnected-(B1-15-Pad30) | — |
| 35 | unconnected-(B1-16-Pad35) | — |
| 34 | unconnected-(B1-17-Pad34) | — |
| 22 | unconnected-(B1-21-Pad22) | — |
| 25 | unconnected-(B1-22-Pad25) | — |
| 11 | unconnected-(B1-26-Pad11) | — |
| 10 | unconnected-(B1-27-Pad10) | — |
| 13 | unconnected-(B1-35-Pad13) | — |
| 19 | unconnected-(B1-37-Pad19) | — |
| 18 | unconnected-(B1-38-Pad18) | — |
| 24 | unconnected-(B1-RX-Pad24) | — |
| 23 | unconnected-(B1-TX-Pad23) | — |
| 3 | unconnected-(B1-VBAT-Pad3) | — |
| 38 | unconnected-(B1-VBAT-Pad38) | — |
| 2 | unconnected-(B1-VUSB-Pad2) | — |
| 6 | unconnected-(B1-~{RST}-Pad6) | — |
