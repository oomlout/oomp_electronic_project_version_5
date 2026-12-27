# Spark Fun Noisy Cricket · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Stereo and mono audio

LIN/RIN via C1/C2. LOUT/ROUT via C3/C4, JP2 can bypass C3. MONO_OUT reaches BTL. POT1 switches VIN to VCC.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C5.2, C6.2, JP1.1, R3.1, R4.1, R5.2, U1.GND |
| 5 | GND | C5.2, C6.2, JP1.1, R3.1, R4.1, R5.2, U1.GND |
| 8 | GND | C5.2, C6.2, JP1.1, R3.1, R4.1, R5.2, U1.GND |
| 7 | LIN | C1.1 |
| 3 | LOUT | C3.-, JP2.2, R4.2 |
| 1 | MONO_OUT | U1.BTL |
| 6 | RIN | C2.1 |
| 4 | ROUT | C4.-, R3.2 |
| 9 | VCC | C6.1, POT1.SW2 (2), R6.2, U1.VDD |
| 10 | VIN | POT1.SW1 (1) |
