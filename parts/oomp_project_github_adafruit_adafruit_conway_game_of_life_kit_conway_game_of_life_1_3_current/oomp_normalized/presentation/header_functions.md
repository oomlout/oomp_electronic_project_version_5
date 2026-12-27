# Conway Game of Life 1.3 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

## E0 · Tile E

Duplicate BCAST, ERX, V+ and ground lands connect neighbouring tiles.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| B3 | BCAST | IC1.23 ((ADC0)PC0), N0.B2, N0.F2, S0.B3, S0.F3, W0.B2, W0.F2 |
| F3 | BCAST | IC1.23 ((ADC0)PC0), N0.B2, N0.F2, S0.B3, S0.F3, W0.B2, W0.F2 |
| B2 | ERX | IC1.24 ((ADC1)PC1) |
| F2 | ERX | IC1.24 ((ADC1)PC1) |
| B4 | GND | C1.-, C2.2, C3.2, IC1.22 (GND2), IC1.8 (GND1), IC2.2 (GND), ICSP0.6, LED1.K (C), LED2.K (C), LED3.K (C), LED4.K (C), LED5.K (C) and 20 more in the pin evidence |
| F4 | GND | C1.-, C2.2, C3.2, IC1.22 (GND2), IC1.8 (GND1), IC2.2 (GND), ICSP0.6, LED1.K (C), LED2.K (C), LED3.K (C), LED4.K (C), LED5.K (C) and 20 more in the pin evidence |
| B1 | V+ | C2.1, IC2.1 (IN), N0.B1, N0.F1, PWR0.1, S0.B1, S0.F1, W0.B1, W0.F1 |
| F1 | V+ | C2.1, IC2.1 (IN), N0.B1, N0.F1, PWR0.1, S0.B1, S0.F1, W0.B1, W0.F1 |

## N0 · Tile N

Duplicate BCAST, NRX, V+ and ground lands connect neighbouring tiles.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| B2 | BCAST | E0.B3, E0.F3, IC1.23 ((ADC0)PC0), S0.B3, S0.F3, W0.B2, W0.F2 |
| F2 | BCAST | E0.B3, E0.F3, IC1.23 ((ADC0)PC0), S0.B3, S0.F3, W0.B2, W0.F2 |
| B4 | GND | C1.-, C2.2, C3.2, E0.B4, E0.F4, IC1.22 (GND2), IC1.8 (GND1), IC2.2 (GND), ICSP0.6, LED1.K (C), LED2.K (C), LED3.K (C) and 20 more in the pin evidence |
| F4 | GND | C1.-, C2.2, C3.2, E0.B4, E0.F4, IC1.22 (GND2), IC1.8 (GND1), IC2.2 (GND), ICSP0.6, LED1.K (C), LED2.K (C), LED3.K (C) and 20 more in the pin evidence |
| B3 | NRX | IC1.25 ((ADC2)PC2) |
| F3 | NRX | IC1.25 ((ADC2)PC2) |
| B1 | V+ | C2.1, E0.B1, E0.F1, IC2.1 (IN), PWR0.1, S0.B1, S0.F1, W0.B1, W0.F1 |
| F1 | V+ | C2.1, E0.B1, E0.F1, IC2.1 (IN), PWR0.1, S0.B1, S0.F1, W0.B1, W0.F1 |

## S0 · Tile S

Duplicate BCAST, SRX, V+ and ground lands connect neighbouring tiles.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| B3 | BCAST | E0.B3, E0.F3, IC1.23 ((ADC0)PC0), N0.B2, N0.F2, W0.B2, W0.F2 |
| F3 | BCAST | E0.B3, E0.F3, IC1.23 ((ADC0)PC0), N0.B2, N0.F2, W0.B2, W0.F2 |
| B4 | GND | C1.-, C2.2, C3.2, E0.B4, E0.F4, IC1.22 (GND2), IC1.8 (GND1), IC2.2 (GND), ICSP0.6, LED1.K (C), LED2.K (C), LED3.K (C) and 20 more in the pin evidence |
| F4 | GND | C1.-, C2.2, C3.2, E0.B4, E0.F4, IC1.22 (GND2), IC1.8 (GND1), IC2.2 (GND), ICSP0.6, LED1.K (C), LED2.K (C), LED3.K (C) and 20 more in the pin evidence |
| B2 | SRX | IC1.26 ((ADC3)PC3) |
| F2 | SRX | IC1.26 ((ADC3)PC3) |
| B1 | V+ | C2.1, E0.B1, E0.F1, IC2.1 (IN), N0.B1, N0.F1, PWR0.1, W0.B1, W0.F1 |
| F1 | V+ | C2.1, E0.B1, E0.F1, IC2.1 (IN), N0.B1, N0.F1, PWR0.1, W0.B1, W0.F1 |

## W0 · Tile W

Duplicate BCAST, WRX, V+ and ground lands connect neighbouring tiles.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| B2 | BCAST | E0.B3, E0.F3, IC1.23 ((ADC0)PC0), N0.B2, N0.F2, S0.B3, S0.F3 |
| F2 | BCAST | E0.B3, E0.F3, IC1.23 ((ADC0)PC0), N0.B2, N0.F2, S0.B3, S0.F3 |
| B4 | GND | C1.-, C2.2, C3.2, E0.B4, E0.F4, IC1.22 (GND2), IC1.8 (GND1), IC2.2 (GND), ICSP0.6, LED1.K (C), LED2.K (C), LED3.K (C) and 20 more in the pin evidence |
| F4 | GND | C1.-, C2.2, C3.2, E0.B4, E0.F4, IC1.22 (GND2), IC1.8 (GND1), IC2.2 (GND), ICSP0.6, LED1.K (C), LED2.K (C), LED3.K (C) and 20 more in the pin evidence |
| B1 | V+ | C2.1, E0.B1, E0.F1, IC2.1 (IN), N0.B1, N0.F1, PWR0.1, S0.B1, S0.F1 |
| F1 | V+ | C2.1, E0.B1, E0.F1, IC2.1 (IN), N0.B1, N0.F1, PWR0.1, S0.B1, S0.F1 |
| B3 | WRX | IC1.27 ((ADC4/SDA)PC4) |
| F3 | WRX | IC1.27 ((ADC4/SDA)PC4) |

## PWR0 · Tile supply

V+ feeds IC2. The second contact is ground.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.-, C2.2, C3.2, E0.B4, E0.F4, IC1.22 (GND2), IC1.8 (GND1), IC2.2 (GND), ICSP0.6, LED1.K (C), LED2.K (C), LED3.K (C) and 21 more in the pin evidence |
| 1 | V+ | C2.1, E0.B1, E0.F1, IC2.1 (IN), N0.B1, N0.F1, S0.B1, S0.F1, W0.B1, W0.F1 |

## ICSP0 · AVR programming

SCK, MISO, MOSI and reset reach the AVR with supply and ground in the exported schematic.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C1.+, C3.1, IC1.20 (AVCC), IC1.21 (AREF), IC1.7 (VCC), IC2.3 (OUT) |
| 6 | GND | C1.-, C2.2, C3.2, E0.B4, E0.F4, IC1.22 (GND2), IC1.8 (GND1), IC2.2 (GND), LED1.K (C), LED2.K (C), LED3.K (C), LED4.K (C) and 21 more in the pin evidence |
| 1 | MISO | IC1.18 ((MISO)PB4), R5.1 |
| 4 | MOSI | IC1.17 ((MOSI/OC2A)PB3), R4.1 |
| 5 | RESET | IC1.1 ((RESET)PC6) |
| 3 | SCK | IC1.19 ((SCK)PB5), R6.1 |
