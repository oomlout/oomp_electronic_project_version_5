# Qwiic GNSS SAM-M8Q · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J6 · I²C access

Connect a controller to the clock and data pair · Exposes EN, EXTINT, PPS, SCL, SDA, ~{RST} · connects to U1 SAM-M8Q / J1 Qwiic_RA

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | EN | R10.1, U6.3 (EN) |
| 1 | EXTINT | U1.19 (EXTINT) |
| 6 | PPS | JP3.2 (B), U1.7 (TIMEPULSE) |
| 2 | SCL | J1.4 (Pin_4), J2.4 (Pin_4), R6.1, U1.12 (SCL) |
| 3 | SDA | J1.3 (Pin_3), J2.3 (Pin_3), R8.1, U1.9 (SDA) |
| 4 | ~{RST} | U1.18 (~{RESET}) |

## J7 · UART serial

Connect serial transmit and receive lines · Exposes 3.3V, GND, RX, TX

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C10.1, C11.1, D5.2 (A), D7.3 (K2), J1.2 (Pin_2), J2.2 (Pin_2), JP1.2 (B), JP2.2 (B), U1.17 (VCC), U1.2 (VCC_IO), U6.5 (VOUT) |
| 5 | GND | BT1.-, C1.2, C9.2, C10.2, C11.2, C14.2, D1.1 (K), D2.1 (K), D3.1 (A1), D7.2 (A), J1.1 (Pin_1), J2.1 (Pin_1) and 15 more in the pin evidence |
| 6 | GND | BT1.-, C1.2, C9.2, C10.2, C11.2, C14.2, D1.1 (K), D2.1 (K), D3.1 (A1), D7.2 (A), J1.1 (Pin_1), J2.1 (Pin_1) and 15 more in the pin evidence |
| 3 | RX | JP4.2 (B), R11.2 |
| 2 | TX | JP5.2 (B), R12.2 |
| 1 | unconnected-(J7-Pin_1-Pad1) | — |
