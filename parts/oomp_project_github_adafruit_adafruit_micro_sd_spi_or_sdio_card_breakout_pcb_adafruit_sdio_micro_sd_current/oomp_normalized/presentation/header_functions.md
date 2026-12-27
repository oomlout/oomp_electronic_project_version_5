# Adafruit SDIO micro SD · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · MicroSD bus

SCLK, CS, DI and DO provide serial card access. DAT1, DAT2 and CARDDET are also exposed.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C2.1, R1.1, R1.2 (1), R1.3 (1), R1.4 (1), R2.1, R2.2 (1), R2.3 (1), X1.4 (SD_VDD) |
| 9 | CARDDET | R2.8 (2), X1.CD1 (CARD_DETECT) |
| 6 | CS | R1.7 (2), X1.2 (CS) |
| 7 | DAT1 | R2.7 (2), X1.8 (DAT1) |
| 8 | DAT2 | R1.8 (2), X1.1 (DAT2) |
| 5 | DI | R1.6 (2), X1.3 (DATA_IN) |
| 4 | DO | R2.6 (2), X1.7 (DATA_OUT) |
| 2 | GND | C1.2, C2.2, X1.6 (GND), X1.MT1 (GND), X1.MT2 (GND) |
| 3 | SCLK | R1.5 (2), X1.5 (SCLK) |
