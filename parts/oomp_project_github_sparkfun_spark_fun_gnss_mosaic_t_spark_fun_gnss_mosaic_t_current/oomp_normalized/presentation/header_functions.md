# SparkFun Timing GNSS Breakout - mosaic-T · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · GNSS controls

ON_OFF, RESET, RDY, PMIC_ON_REQ and status lines reach U1. Check VIN, VBATT, VUSB and 3.3V separately.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C4.1, C5.1, C7.1, C8.1, C9.1, D1.3 (K2), J1.4 (VDD), L1.1, PWR1.2 (B), R1.2, R2.2 and 21 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, D1.2 (A), D2.1 (K), D3.1 (K) and 152 more in the pin evidence |
| 9 | LOG_LED | LOG1.2 (B), U1.B2 (LOG_LED), D7.3 (K2) |
| 11 | ON_OFF | U1.A10 (ONOFF), D8.3 (K2), D8.4 (K3) |
| 10 | PMIC_ON_REQ | U1.B16 (PMIC_ON_REQ), D8.1 (K1), D8.5 (K4) |
| 8 | PVT_LED | PVT1.2 (B), U1.A14 (GP_LED), D7.4 (K3) |
| 7 | RDY | U1.A12 (MODULE_RDY), D7.5 (K4) |
| 5 | VBATT | U1.B8 (VDD_BAT), VBATT1.2 (B) |
| 3 | VIN | D19.2 (A) |
| 4 | VUSB | U1.A8 (V_USB), D17.5 (VCC), J7.VBUS, D18.2 (A) |
| 6 | ~{RESET} | C3.1, R3.1, U1.A11 (~{RESET}), D7.1 (K1) |

## J4 · UART and timing

RX/TX 1, 2 and 4 reach U1. PPS uses U2. EVENT_A and EVENT_B use R8 and R9. Check handshakes on 1 and 2.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C4.1, C5.1, C7.1, C8.1, C9.1, D1.3 (K2), J1.4 (VDD), L1.1, PWR1.2 (B), R1.2, R2.2 and 21 more in the pin evidence |
| 6 | CTS1 | U1.E1 (COM1_CTS), D13.4 (K3) |
| 10 | CTS2 | U1.J1 (COM2_CTS), D12.4 (K3) |
| 18 | EVENT_A | R8.2, D15.1 (K1), D15.5 (K4) |
| 19 | EVENT_B | R9.2, D15.3 (K2), D15.4 (K3) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, D1.2 (A), D2.1 (K), D3.1 (K) and 152 more in the pin evidence |
| 13 | GP1 | U1.AA4 (GPIO_1), D11.3 (K2) |
| 14 | GP2 | U1.L3 (GPIO_2), D11.4 (K3) |
| 16 | LOG_BTN | R13.2, U1.K3 (LOG_BTN), D10.1 (K1) |
| 17 | PPS | PPS1.2 (B), U2.7 (1B), D10.3 (K2), D10.4 (K3) |
| 15 | RTK_LED | RTK1.2 (B), U1.M3 (GP_LED2), D10.5 (K4) |
| 5 | RTS1 | U1.C1 (COM1_RTS), D13.3 (K2) |
| 9 | RTS2 | U1.G1 (COM2_RTS), D12.3 (K2) |
| 3 | RX1 | U1.B1 (COM1_RX), D13.5 (K4) |
| 7 | RX2 | U1.F1 (COM2_RX), D12.5 (K4) |
| 11 | RX4 | U1.D3 (COM4_RX), D11.5 (K4) |
| 4 | TX1 | U1.D1 (COM1_TX), D13.1 (K1) |
| 8 | TX2 | U1.H1 (COM2_TX), D12.1 (K1) |
| 12 | TX4 | U1.E3 (COM4_TX), D11.1 (K1) |
