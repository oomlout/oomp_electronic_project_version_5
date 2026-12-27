# Adafruit Qualia S3 RGB666 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Peripheral SPI

CS, MISO, MOSI and SCK reach U3 alongside A0, A1, reset, boot and TXD0 alone.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.2, C10.2, C11.2, C14.2, C15.2, C18.1, C19.1, C20.1, C22.1, C23.1, C24.1, CONN1.2 (V+) and 18 more in the pin evidence |
| 3 | A0 | D2.C, R9.2, U3.10 (IO17) |
| 4 | A1 | SJ7.1, U3.9 (IO16) |
| 10 | BOOT0_B4 | BOOT0.B (S), BOOT0.B' (S1), J1.20 (MS), U3.27 (IO0_BOOT0) |
| 5 | CS | R7.1, U3.8 (IO15) |
| 1 | GND | BOOT0.A (P), BOOT0.A' (P1), C1.2, C2.1, C3.1, C4.2, C5.1, C6.2, C7.1, C8.2, C9.2, C10.1 and 59 more in the pin evidence |
| 7 | MISO | U3.6 (IO6) |
| 6 | MOSI | U3.7 (IO7) |
| 8 | SCK | U3.5 (IO5) |
| 9 | TXD0 | U3.37 (TXD0) |
| 11 | ~{RESET} | C17.1, R16.1, RST0.2 (S), U3.3 (EN) |

## JP2 · Double tap

DBLTAP contact at the controller.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DBLTAP | C21.1, R17.2, U3.4 (IO4) |
