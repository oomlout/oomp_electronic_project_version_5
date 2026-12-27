# Adafruit MAX9744 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Amp controls

SDA and SCL cross Q2 and Q3. LEFTIN and RIGHTIN feed the input capacitors. Address, mute, shutdown and sync use separate paths.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | ADDR1_5V | D3.C |
| 12 | ADDR2_5V | D2.C |
| 3 | AGND | C5.2, FB1.1 (P$1), SJ1.1, X1.2, X2.1 (P$1) |
| 13 | GND | C1.-, C2.2, C3.2, C4.2, C7.2, C9.1, C10.1, C11.1, C16.2, C17.1, CN1.GND, CN1.GNDBREAK and 21 more in the pin evidence |
| 2 | LEFTIN | C22.1, X1.3, X2.2 (P$5) |
| 8 | MUTE_INV | Q4.1 (G), R15.2 |
| 1 | RIGHTIN | C23.1, X1.1, X2.3 (P$2) |
| 5 | SCL_5V0 | Q3.3 (D), R5.1 |
| 4 | SDA_5V0 | Q2.3 (D), R4.1 |
| 7 | SHDN_5V | D1.C |
| 9 | SYNCOUT | U1.26 (SYNCOUT) |
| 10 | SYNC_5V | D4.C |
| 14 | VDD | C1.+, C2.1, C3.1, C10.2, C11.2, Q1.2 (S), U1.29 (PVDD), U1.30 (PVDD), U1.4 (PVDD), U1.5 (PVDD), U2.1 (IN), U2.3 (EN) |
| 6 | VDDIO | R4.2, R5.2 |
