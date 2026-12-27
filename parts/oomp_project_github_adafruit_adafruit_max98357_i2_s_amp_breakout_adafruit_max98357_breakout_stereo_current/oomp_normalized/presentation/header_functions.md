# Adafruit MAX98357 Breakout Stereo · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Stereo I²S and gain

BCLK, LRCLK and DIN reach both MAX98357A devices. GAIN shares SJ1. SD_MODE wiring differs by channel.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | BCLK | LEFTAMP0.16 (BCLK), RIGHTAMP0.16 (BCLK) |
| 5 | DIN | LEFTAMP0.1 (DIN), RIGHTAMP0.1 (DIN) |
| 6 | GAIN | LEFTAMP0.2 (GAIN), RIGHTAMP0.2 (GAIN), SJ1.2 |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, LEFTAMP0.11 (GND), LEFTAMP0.15 (GND), LEFTAMP0.3 (GND), LEFTAMP0.THERMAL (GND) and 5 more in the pin evidence |
| 4 | LRCLK | LEFTAMP0.14 (LRCLK), RIGHTAMP0.14 (LRCLK) |
| 1 | VDD | C1.1, C2.1, C3.1, C6.1, LEFTAMP0.4 (~{SD_MODE}), LEFTAMP0.7 (VDD), LEFTAMP0.8 (VDD), R1.2, R2.2, RIGHTAMP0.7 (VDD), RIGHTAMP0.8 (VDD), UNK3V0.2 |
