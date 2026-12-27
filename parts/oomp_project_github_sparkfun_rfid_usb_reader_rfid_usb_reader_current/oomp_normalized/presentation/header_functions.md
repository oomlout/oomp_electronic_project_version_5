# RFID USB Reader · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · RFID antenna and serial data

ANT1 and ANT2 share this header with CP, TX-O, TX-O-RS232, supply and ground.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | ANT1 | U1.3 (ANT1) |
| 2 | ANT2 | U1.4 (ANT2) |
| 1 | CP | U1.5 (CP) |
| 6 | GND | C1.1, C4.2, C5.2, C6.-, J10.GND, J10.GND2 (GND), Q1.2 (E), R3.1, R10.1, U1.1 (GND), U1.7 (FS), U5.1 (GND) |
| 5 | TX-O | U1.9 (DATA), U5.3 (RXI) |
| 4 | TX-O-RS232 | U1.8 (D1) |
| 7 | VCC | BUZZ0.2, C1.2, C5.1, C6.+, J10.VBUS1 (VBUS), J10.VBUS2 (VBUS), LED1.A, U1.11 (VCC), U1.2 (RES), U5.16 (VCC) |
