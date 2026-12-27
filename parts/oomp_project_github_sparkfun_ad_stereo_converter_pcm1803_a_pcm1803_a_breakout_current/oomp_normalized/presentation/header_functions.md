# PCM1803 A Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²S audio

Exposes 3.3V, BCK, BPAS, DOUT, LRCK, PDWN · connects to U3 PCM1803SMD

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | 3.3V | C6.A (+), C8.1, U2.5 (OUT), U3.14 (VDD), U4.1 (EN), U4.4 (VCC) |
| 3 | BCK | U3.11 (BCK) |
| 1 | BPAS | U3.8 (BPAS) |
| 4 | DOUT | U3.12 (DOUT) |
| 2 | LRCK | U3.10 (LRCK) |
| 5 | PDWN | U3.7 (PDWN) |

## JP3 · Stereo input and ADC mode

VINL and VINR are the audio inputs. FMT0, FMT1, MD0 and MD1 select the converter format and mode.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | FMT0 | U3.17 (FMT0) |
| 6 | FMT1 | U3.18 (FMT1) |
| 8 | GND | C1.2, C2.C (-), C5.C (-), C7.2, C11.C (-), C12.2, C13.C (-), C14.2, SJ3.1, U1.2 (GND), U3.16 (OSR), U3.6 (GNDA) |
| 5 | MD0 | U3.19 (MD0) |
| 4 | MD1 | U3.20 (MD1) |
| 1 | VCC | C1.1, C2.A (+), U1.1 (IN), U1.3 (EN) |
| 2 | VINL | U3.1 (VINL) |
| 3 | VINR | U3.2 (VINR) |
