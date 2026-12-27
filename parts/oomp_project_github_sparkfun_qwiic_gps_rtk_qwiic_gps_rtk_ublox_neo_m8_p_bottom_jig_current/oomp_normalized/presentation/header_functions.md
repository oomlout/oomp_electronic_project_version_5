# Qwiic GPS RTK ublox NEO M8 P Bottom Jig · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm target identity and fixture connections. Schematic mentions NEO-M8P but PCB text says Spectral Triad SEN-15050.

## J1 · I²C access + SPI access + UART serial

Exposes 3.3V, 5V, GND, RXI/MOSI, SCL/SCK, SDA/!CS, TXO/MISO

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | J3.2 (VCC) |
| 2 | 5V | — |
| 1 | GND | J3.1 (GND), MT_FAIL0.C, MT_PASS0.C, PT_FAIL0.C, PT_PASS0.C, U1.1 (GND), U1.31 (GND), U2.7 (GND) |
| 5 | RXI/MOSI | — |
| 7 | SCL/SCK | J3.4 (SCL) |
| 4 | SDA/!CS | J3.3 (SDA) |
| 6 | TXO/MISO | — |

## JP15 · Clock output

Access the timing signal · Exposes FENCE_STAT, INT, PPS, RTK_STAT, !RESET, !SAFE

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | FENCE_STAT | — |
| 1 | INT | — |
| 4 | PPS | — |
| 5 | RTK_STAT | — |
| 3 | !RESET | — |
| 2 | !SAFE | — |

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL/SCK, SDA/!CS

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | J1.3 |
| 1 | GND | J1.1, MT_FAIL0.C, MT_PASS0.C, PT_FAIL0.C, PT_PASS0.C, U1.1 (GND), U1.31 (GND), U2.7 (GND) |
| 4 | SCL/SCK | J1.7 |
| 3 | SDA/!CS | J1.4 |
