# Adafruit TLV320 DAC3100 I2 S DAC · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · DAC bus and speaker

SPKM/SPKP reach X1. SCL and SDA pull to 3.3V. DATA_IN, WORDSEL_IN, BITCLK_IN and MCLK reach U1.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | AGND | C3.2, C4.2, C11.2, C12.2, C15.2, C16.2, C19.2, C20.2, C21.2, C22.2, SJ1.3, U1.1 (IOVSS) and 11 more in the pin evidence |
| 7 | BITCLK_IN | U1.7 (BCLK) |
| 5 | DATA_IN | U1.5 (DIN) |
| 8 | MCLK | U1.8 (MCLK) |
| 3 | SCL | R9.1, U1.10 (SCL) |
| 4 | SDA | R8.1, U1.9 (SDA) |
| 9 | SPKM | U1.19 (SPKM), U1.23 (SPKM), X1.2 |
| 10 | SPKP | U1.22 (SPKP), U1.26 (SPKP), X1.1 |
| 1 | VIN | C3.1, C11.1, C19.1, U1.21 (SPKVDD), U1.24 (SPKVDD), U2.1 (IN), U2.3 (EN), U3.1 (IN), U3.3 (EN) |
| 6 | WORDSEL_IN | U1.6 (WCLK) |

## JP1 · Analog audio and reset

MIC has a copper link to MICDET at SJ1. MICBIAS via R3. AIN1/2, GPIO1, reset and coupled OUTR/L.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | AIN1 | U1.13 (AIN1) |
| 3 | AIN2 | U1.14 (AIN2) |
| 4 | GPIO1 | U1.32 (GPIO1) |
| 8 | MIC | R3.1, SJ1.2, X3.1 (RING) |
| 1 | MICBIAS | R3.2, U1.12 (MICBIAS) |
| 7 | OUTL | C1.2, X3.4 (TIP), X3.6 (TIP_SW) |
| 6 | OUTR | C2.2, X3.3 (RING2), X3.5 (R2_SW) |
| 5 | ~{RESET} | R1.1, U1.31 (~{RESET}) |
