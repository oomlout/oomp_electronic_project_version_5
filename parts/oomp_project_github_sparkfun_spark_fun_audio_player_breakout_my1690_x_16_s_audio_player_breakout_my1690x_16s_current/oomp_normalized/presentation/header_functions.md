# Audio Player Breakout MY1690X-16S · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · USB supply access

VUSB reaches J4 and D3. Pin 2 is GND.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.2, C6.2, C7.2, C8.2, C9.2, D1.1 (K), D4.1 (K), D6.2 (GND), J1.R2, J2.3 (Pin_3) and 10 more in the pin evidence |
| 1 | VUSB | D3.2 (A), D6.5 (VCC), J4.VBUS |

## J2 · Stereo DAC outputs

DAC_L and DAC_R reach U2 through C5 and C4 and share J1 tip and first ring. GND is direct.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | DAC_L | C5.2, J1.T |
| 1 | DAC_R | C4.2, J1.R1 |
| 3 | GND | C1.2, C2.2, C3.2, C6.2, C7.2, C8.2, C9.2, D1.1 (K), D4.1 (K), D6.2 (GND), J1.R2, J3.2 (Pin_2) and 10 more in the pin evidence |

## J5 · Player serial control

Q1 translates MY_RX to U2 RX. MY_TX is direct. BUSY, SD_DET, VIN and GND share this row.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | BUSY | JP1.2 (B), U2.2 (BUSY) |
| 1 | GND | C1.2, C2.2, C3.2, C6.2, C7.2, C8.2, C9.2, D1.1 (K), D4.1 (K), D6.2 (GND), J1.R2, J2.3 (Pin_3) and 10 more in the pin evidence |
| 3 | MY_RX | Q1.3 (D), R4.1 |
| 4 | MY_TX | U2.13 (TX) |
| 2 | VIN | D2.2 (A) |
| 5 | ~{SD_DET} | J6.9 (~{DET}), R6.2 |
