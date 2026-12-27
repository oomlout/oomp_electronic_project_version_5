# Adafruit Mini Sparkle Motion · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · ESP32 I/O

IO14 and IO25 through IO27 reach X4 with 3.3V and GND.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C10.1, C11.1, C14.1, C15.1, CONN1.2 (V+), IC1.1 (VIO), IC1.3 (VDD5), IC1.6 (V3), IC2.5 (VDD), LED1.2 (VDD), R1.2 and 7 more in the pin evidence |
| 1 | GND | C1.2, C3.2, C4.2, C5.2, C7.2, C10.2, C11.2, C14.2, C15.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT) and 56 more in the pin evidence |
| 3 | IO14 | X4.16 (IO14/A2_6) |
| 5 | IO25 | X4.13 (IO25/DAC1/A2_8) |
| 6 | IO26 | X4.14 (IO26/DAC2/A2_9) |
| 4 | IO27 | X4.15 (IO27/A2_7) |

## JP1 · LED data

R13 and R14 connect S1 and S2 to IC5. Check +5V load.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +5V | C3.1, C5.1, C7.1, IC1.9 (VBUS), IC5.5 (VCC), PTC1.P$1 (1), R9.2, U2.1 (IN), U2.3 (EN) |
| 4 | GND | C1.2, C3.2, C4.2, C5.2, C7.2, C10.2, C11.2, C14.2, C15.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT) and 56 more in the pin evidence |
| 3 | S1 | R13.2 |
| 2 | S2 | R14.2 |
