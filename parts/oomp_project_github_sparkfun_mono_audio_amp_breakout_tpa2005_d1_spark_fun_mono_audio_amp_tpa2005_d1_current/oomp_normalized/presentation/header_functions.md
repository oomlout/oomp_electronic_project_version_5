# Spark Fun Mono Audio Amp TPA2005 D1 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Amplifier inputs

IN+ needs SJ1 or external volume wiring to reach C4. IN- feeds C3. R1A0 and R2A0 are DNP.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | IN+ | JP4.1, SJ1.2 |
| 2 | IN- | C3.1, JP4.3 |

## JP3 · Speaker output

Pins 1 and 2 reach OUT+ and OUT- on U1 directly. Neither contact is ground.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | OUT+ | U1.5 (OUT+) |
| 2 | OUT- | U1.8 (OUT-) |

## JP1 · Supply and shutdown

SDN* reaches U1 shutdown, R5 to VCC and R3 to Q1 base. VCC and GND supply U1.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.2, Q1.2 (E), U1.10 (GND), U1.11 (GND), U1.12 (GND), U1.13 (GND), U1.7 (GND) |
| 1 | SDN* | R3.1, R5.1, U1.1 (SHUTDOWN) |
| 2 | VCC | C1.1, C2.1, R4.2, R5.2, U1.6 (VDD) |

## JP4 · Volume control contacts

IN+ and IN- flank pin 2 to C4. SJ1 may bypass the external control. Link state unknown.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | IN+ | JP2.1, SJ1.2 |
| 3 | IN- | C3.1, JP2.2 |
| 2 | Net-(C4-Pad1) | C4.1, SJ1.1 |
