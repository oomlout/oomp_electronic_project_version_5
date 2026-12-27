# Spark Fun Transceiver Breakout NRF24 LU1 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Digital I/O

Connect external digital inputs or outputs · Exposes /RESET, GND, P0.0, P0.1, P0.2, P0.3, P0.4 and more · connects to U2 NRF24LU1 / R5 10k

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | /RESET | R5.2, U2.P$8 (/RESET) |
| 7 | GND | C1.C (-), C2.2, C3.1, C4.1, C5.2, C6.2, C7.1, C8.2, C10.2, C11.2, C13.1, C14.C (-) and 15 more in the pin evidence |
| 6 | P0.0 | U2.P$10 (P0.0) |
| 5 | P0.1 | U2.P$11 (P0.1) |
| 4 | P0.2 | U2.P$13 (P0.2) |
| 3 | P0.3 | U2.P$14 (P0.3) |
| 2 | P0.4 | U2.P$15 (P0.4) |
| 1 | P0.5 | U2.P$16 (P0.5) |
| 9 | PROG | R4.2, U2.P$7 (PROG) |
| 10 | VIN | U1.1 (IN), U1.3 (EN) |
