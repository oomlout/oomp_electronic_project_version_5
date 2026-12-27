# Adafruit TS2012 TPA2012 Class D Audio Amp · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Stereo input and mode

Four differential input contacts feed C5–8. Separate shutdowns and GAIN0/1 pull to VDD. SW1 can ground gain lines.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | GAIN0 | R2.1, SW1.1OFF, U1.15 (G0) |
| 10 | GAIN1 | R1.1, SW1.2OFF, U1.1 (G1) |
| 2 | GND | C1.2, C3.1, C4.2, FB2.1 (P$1), SW1.1ON, SW1.2ON, U1.12 (PGND), U1.21 (THERMAL), U1.4 (PGND) |
| 6 | IN_L_N | C5.1 |
| 7 | IN_L_P | C6.1 |
| 5 | IN_R_N | C8.1 |
| 4 | IN_R_P | C7.1 |
| 8 | SHUTDOWN_L | R3.1, U1.7 (SHUTDOWN_L) |
| 3 | SHUTDOWN_R | R4.1, U1.8 (SHUTDOWN_R) |
| 1 | VDD | C1.1, C4.1, FB1.1 (P$1), R1.2, R2.2, R3.2, R4.2, U1.13 (PVDD), U1.3 (PVDD) |
