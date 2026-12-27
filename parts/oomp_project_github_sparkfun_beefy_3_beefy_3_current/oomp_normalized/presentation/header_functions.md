# Beefy 3 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Verify U2 marked FTS31XS-U against the FT231XS symbol.

## JP2 · UART serial

Connect serial transmit and receive lines · Exposes 3.3V, GND, RXI, TXO, ~{CTS}, ~{DTR} · connects to U2 FTS31XS-U

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C2.1, U1.5 (OUT) |
| 1 | GND | C1.2, C2.2, C3.2, C4.C (-), C5.2, JP1.GND1 (GND), U1.2 (GND), U2.16 (GND), U2.6 (GND) |
| 5 | RXI | U2.4 (RXD) |
| 4 | TXO | U2.20 (TXD) |
| 2 | ~{CTS} | U2.9 (~{CTS}) |
| 6 | ~{DTR} | U2.1 (~{DTR}) |
