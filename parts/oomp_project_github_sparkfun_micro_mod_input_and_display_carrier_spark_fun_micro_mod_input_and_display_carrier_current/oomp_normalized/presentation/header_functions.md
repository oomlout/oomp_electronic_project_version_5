# Spark Fun Micro Mod Input and Display Carrier · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J8 · Host signals

RX1/TX1, A0/A1 and CAN-RX/TX reach J1 with V_USB, 3.3V and ground. CAN pins are logic, without a transceiver.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C6.1, C7.1, C12.1, D3.P4 (VCC), D4.P4 (VCC), D5.P4 (VCC), D6.P4 (VCC), D7.P4 (VCC), D8.P4 (VCC), J1.2 (3.3V), J1.74 (3.3V), J2.VCC and 20 more in the pin evidence |
| 9 | A0 | J1.34 (A0) |
| 8 | A1 | J1.38 (A1) |
| 4 | CAN-RX | J1.41 (CAN-RX) |
| 5 | CAN-TX | J1.43 (CAN-TX) |
| 2 | GND | C6.2, C7.2, C12.2, D3.P3 (GND), D4.P3 (GND), D5.P3 (GND), D6.P3 (GND), D7.P3 (GND), D8.P3 (GND), H5.1, J1.1 (GND), J1.33 (GND) and 59 more in the pin evidence |
| 6 | RX1 | J1.19 (RX1) |
| 7 | TX1 | J1.17 (TX1) |
| 1 | V_USB | BYP0.1, F2.1, J3.VBUS1 (VBUS), J3.VBUS2 (VBUS) |

## J7 · SWD programming

Access MicroMod J1 via SWD clock, data and reset with 3.3V and ground. No full JTAG path established.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C6.1, C7.1, C12.1, D3.P4 (VCC), D4.P4 (VCC), D5.P4 (VCC), D6.P4 (VCC), D7.P4 (VCC), D8.P4 (VCC), J1.2 (3.3V), J1.74 (3.3V), J2.VCC and 20 more in the pin evidence |
| 3 | GND | C6.2, C7.2, C12.2, D3.P3 (GND), D4.P3 (GND), D5.P3 (GND), D6.P3 (GND), D7.P3 (GND), D8.P3 (GND), H5.1, J1.1 (GND), J1.33 (GND) and 57 more in the pin evidence |
| 5 | GND | C6.2, C7.2, C12.2, D3.P3 (GND), D4.P3 (GND), D5.P3 (GND), D6.P3 (GND), D7.P3 (GND), D8.P3 (GND), H5.1, J1.1 (GND), J1.33 (GND) and 57 more in the pin evidence |
| 9 | GND | C6.2, C7.2, C12.2, D3.P3 (GND), D4.P3 (GND), D5.P3 (GND), D6.P3 (GND), D7.P3 (GND), D8.P3 (GND), H5.1, J1.1 (GND), J1.33 (GND) and 57 more in the pin evidence |
| 4 | SWDCK | J1.21 (SWDCK), TP1.P$1 (1) |
| 2 | SWDIO | J1.23 (SWDIO) |
| 6 | unconnected-(J7-SWO-Pad6) | — |
| 10 | !RESET | J1.6 (~{RESET}), J4.5, R3.1, S1.3 (2), S1.4 (2), U2.4 ((~{RESET})PB3) |
