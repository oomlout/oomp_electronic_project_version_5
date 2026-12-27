# exp Lo Ra BLE Thing Plus · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · Power and I2C

U3 D3-9 including A6/7 and labelled SDA1/SCL1. Separate from J6. Also EN, V_BATT and V_USB.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | EN | R3.1, U2.3 (EN) |
| 1 | V_BATT | C3.1, D2.A, J1.2 (+), U1.3 (VBAT) |
| 3 | V_USB | C2.1, D1.A, D3.A, U1.4 (VIN), J5.VBUS1 (VBUS), J5.VBUS2 (VBUS) |
| 10 | ~{D3/A6} | U3.E7 (GPIO31) |
| 9 | ~{D4} | U3.E1 (GPIO10) |
| 8 | ~{D5} | U3.D2 (GPIO30) |
| 7 | ~{D6} | U3.F2 (GPIO37) |
| 6 | ~{D7} | U3.E3 (GPIO24) |
| 5 | ~{D8} | U3.G4 (GPIO46) |
| 4 | ~{D9/A7} | J2.6 (SWO), U3.F8 (GPIO33) |
| 12 | ~{D16/SDA1} | U3.E2 (GPIO9) |
| 11 | ~{D17/SCL1} | U3.F1 (GPIO8) |

## J4 · Thing Plus signals

U3 UART1, D2, SPI on D11-13, A0-5 and reset with 3.3V and ground. One open pad.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C5.1, C8.1, C9.1, C10.1, ISO0.1, J2.1 (VCC), LED0.2, U3.H2 (V_LORA), U3.H4 (V_BT), U3.H6 (V_DIGITAL), U3.H8 (V_ANALOG), C11.1 and 7 more in the pin evidence |
| 4 | GND | C2.2, C3.2, C4.2, C5.2, C6.1, C7.1, C8.2, C9.2, C10.2, D4.C, J1.1 (-), J2.3 (GND) and 51 more in the pin evidence |
| 3 | unconnected-(J4-Pad3) | — |
| 14 | ~{D0/RXI-1} | U3.D8 (GPIO19) |
| 15 | ~{D1/TXO-1} | U3.A9 (GPIO18) |
| 16 | ~{D2} | U3.A8 (GPIO41) |
| 12 | ~{D11/MOSI} | U3.H9 (GPIO28) |
| 13 | ~{D12/MISO} | U3.G3 (GPIO25) |
| 11 | ~{D13/SCK} | U3.J8 (GPIO27) |
| 5 | ~{D19/A0} | U3.G8 (GPIO13) |
| 6 | ~{D20/A1} | U3.G9 (GPIO12) |
| 7 | ~{D21/A2} | U3.G6 (GPIO32) |
| 8 | ~{D22/A3} | U3.F7 (GPIO35) |
| 9 | ~{D23/A4} | U3.E8 (GPIO34) |
| 10 | ~{D24/A5} | U3.B9 (GPIO11) |
| 1 | ~{RESET} | J2.10 (~{RESET}), U3.C1 (NRESET), C1.2, C15.1, R11.1, S1.3 (2), S1.4 (2) |

## J2 · SWD programming

Access U3 via SWD clock, data and reset with 3.3V and ground. No full JTAG path established.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C5.1, C8.1, C9.1, C10.1, ISO0.1, J4.2, LED0.2, U3.H2 (V_LORA), U3.H4 (V_BT), U3.H6 (V_DIGITAL), U3.H8 (V_ANALOG), C11.1 and 7 more in the pin evidence |
| 3 | GND | C2.2, C3.2, C4.2, C5.2, C6.1, C7.1, C8.2, C9.2, C10.2, D4.C, J1.1 (-), J4.4 and 49 more in the pin evidence |
| 5 | GND | C2.2, C3.2, C4.2, C5.2, C6.1, C7.1, C8.2, C9.2, C10.2, D4.C, J1.1 (-), J4.4 and 49 more in the pin evidence |
| 9 | GND | C2.2, C3.2, C4.2, C5.2, C6.1, C7.1, C8.2, C9.2, C10.2, D4.C, J1.1 (-), J4.4 and 49 more in the pin evidence |
| 4 | SWDCK | TP6.P$1 (1), U3.C2 (GPIO20) |
| 2 | SWDIO | TP1.P$1 (1), U3.G5 (GPIO21) |
| 6 | ~{D9/A7} | J3.4, U3.F8 (GPIO33) |
| 10 | ~{RESET} | J4.1, U3.C1 (NRESET), C1.2, C15.1, R11.1, S1.3 (2), S1.4 (2) |
