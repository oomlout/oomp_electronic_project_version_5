# RGB LCD Shield Rev B · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U1 · Arduino LCD control

SCL and SDA control the LCD expander alongside reset and the supply rails.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5V | +5V | IC1.18 (~{RESET}), IC1.9 (VDD), SJ1.1, TM1.1 (E), U$1.15 (ANODE), U$1.2 (VDD) |
| 3V | 3.3V | SJ1.3 |
| GND | GND | DOWN0.B (S), DOWN0.B' (S1), IC1.10 (VSS), IC1.15 (A0), IC1.16 (A1), IC1.17 (A2), LEFT0.B (S), LEFT0.B' (S1), RESET0.A (P), RESET0.A' (P1), RIGHT0.B (S), RIGHT0.B' (S1) and 6 more in the pin evidence |
| GND1 | GND | DOWN0.B (S), DOWN0.B' (S1), IC1.10 (VSS), IC1.15 (A0), IC1.16 (A1), IC1.17 (A2), LEFT0.B (S), LEFT0.B' (S1), RESET0.A (P), RESET0.A' (P1), RIGHT0.B (S), RIGHT0.B' (S1) and 6 more in the pin evidence |
| GND2 | GND | DOWN0.B (S), DOWN0.B' (S1), IC1.10 (VSS), IC1.15 (A0), IC1.16 (A1), IC1.17 (A2), LEFT0.B (S), LEFT0.B' (S1), RESET0.A (P), RESET0.A' (P1), RIGHT0.B (S), RIGHT0.B' (S1) and 6 more in the pin evidence |
| A4 | Net-(U1-A4/SDA) | SJ3.2 |
| A5 | Net-(U1-A5/SCL) | SJ2.1 |
| RESET | RESET | RESET0.B (S), RESET0.B' (S1) |
| SCL | SCL | IC1.12 (SCL), R1.1, SJ2.2 |
| SDA | SDA | IC1.13 (SDA), R2.1, SJ3.1 |
| VIN | VIN | — |
| A0 | unconnected-(U1-PadA0) | — |
| A1 | unconnected-(U1-PadA1) | — |
| A2 | unconnected-(U1-PadA2) | — |
| A3 | unconnected-(U1-PadA3) | — |
| AREF | unconnected-(U1-PadAREF) | — |
| D0 | unconnected-(U1-PadD0) | — |
| D1 | unconnected-(U1-PadD1) | — |
| D2 | unconnected-(U1-PadD2) | — |
| D3 | unconnected-(U1-PadD3) | — |
| D4 | unconnected-(U1-PadD4) | — |
| D5 | unconnected-(U1-PadD5) | — |
| D6 | unconnected-(U1-PadD6) | — |
| D7 | unconnected-(U1-PadD7) | — |
| D8 | unconnected-(U1-PadD8) | — |
| D9 | unconnected-(U1-PadD9) | — |
| D10 | unconnected-(U1-PadD10) | — |
| D11 | unconnected-(U1-PadD11) | — |
| D12 | unconnected-(U1-PadD12) | — |
| D13 | unconnected-(U1-PadD13) | — |
