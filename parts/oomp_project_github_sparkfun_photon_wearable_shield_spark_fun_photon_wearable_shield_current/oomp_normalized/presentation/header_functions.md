# Spark Fun Photon Wearable Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP25 · Analog and serial row

A0 to A5, DAC, RX, TX and WKP share the row with VIN and ground.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/contact`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12A | A0 | J12.1, JP12.1 |
| 12B | A0 | J12.1, JP12.1 |
| 11A | A1 | J11.1, JP11.1 |
| 11B | A1 | J11.1, JP11.1 |
| 10A | A2 | J10.1, JP10.1 |
| 10B | A2 | J10.1, JP10.1 |
| 9A | A3 | J9.1, JP9.1 |
| 9B | A3 | J9.1, JP9.1 |
| 8A | A4 | J8.1, JP8.1 |
| 8B | A4 | J8.1, JP8.1 |
| 7A | A5 | J7.1, JP7.1 |
| 7B | A5 | J7.1, JP7.1 |
| 6A | DAC | J6.1, JP6.1 |
| 6B | DAC | J6.1, JP6.1 |
| 2A | GND | J2.1, J16.1, JP2.1, JP16.1, JP26.4A (4), JP26.4B (4) |
| 2B | GND | J2.1, J16.1, JP2.1, JP16.1, JP26.4A (4), JP26.4B (4) |
| 4A | RX | J4.1, JP4.1 |
| 4B | RX | J4.1, JP4.1 |
| 3A | TX | J3.1, JP3.1 |
| 3B | TX | J3.1, JP3.1 |
| 1A | VIN | J1.1, JP1.1 |
| 1B | VIN | J1.1, JP1.1 |
| 5A | WKP | J5.1, JP5.1 |
| 5B | WKP | J5.1, JP5.1 |

## JP26 · Digital and battery row

D0 to D7 accompany reset, VBAT, 3V3 and ground.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/contact`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1A | 3V3 | J13.1, JP13.1 |
| 1B | 3V3 | J13.1, JP13.1 |
| 12A | D0 | J24.1, JP24.1 |
| 12B | D0 | J24.1, JP24.1 |
| 11A | D1 | J23.1, JP23.1 |
| 11B | D1 | J23.1, JP23.1 |
| 10A | D2 | J22.1, JP22.1 |
| 10B | D2 | J22.1, JP22.1 |
| 9A | D3 | J21.1, JP21.1 |
| 9B | D3 | J21.1, JP21.1 |
| 8A | D4 | J20.1, JP20.1 |
| 8B | D4 | J20.1, JP20.1 |
| 7A | D5 | J19.1, JP19.1 |
| 7B | D5 | J19.1, JP19.1 |
| 6A | D6 | J18.1, JP18.1 |
| 6B | D6 | J18.1, JP18.1 |
| 5A | D7 | J17.1, JP17.1 |
| 5B | D7 | J17.1, JP17.1 |
| 4A | GND | J2.1, J16.1, JP2.1, JP16.1, JP25.2A (2), JP25.2B (2) |
| 4B | GND | J2.1, J16.1, JP2.1, JP16.1, JP25.2A (2), JP25.2B (2) |
| 2A | RST | J14.1, JP14.1 |
| 2B | RST | J14.1, JP14.1 |
| 3A | VBAT | J15.1, JP15.1 |
| 3B | VBAT | J15.1, JP15.1 |

## JP1 · Photon VIN

VIN reaches one host contact and the matching outer pad.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VIN | J1.1, JP25.1A (1), JP25.1B (1) |

## JP10 · Photon A2

A2 reaches one host contact and the matching outer pad.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A2 | J10.1, JP25.10A (10), JP25.10B (10) |

## JP11 · Photon A1

A1 reaches one host contact and the matching outer pad.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A1 | J11.1, JP25.11A (11), JP25.11B (11) |

## JP12 · Photon A0

A0 reaches one host contact and the matching outer pad.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | J12.1, JP25.12A (12), JP25.12B (12) |

## JP13 · Photon 3V3

3V3 reaches one host contact and the matching outer pad.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3V3 | J13.1, JP26.1A (1), JP26.1B (1) |

## JP14 · Photon RST

RST reaches one host contact and the matching outer pad.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | RST | J14.1, JP26.2A (2), JP26.2B (2) |

## JP15 · Photon VBAT

VBAT reaches one host contact and the matching outer pad.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VBAT | J15.1, JP26.3A (3), JP26.3B (3) |

## JP16 · Photon GND

GND reaches one host contact and the matching outer pad.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | J2.1, J16.1, JP2.1, JP25.2A (2), JP25.2B (2), JP26.4A (4), JP26.4B (4) |

## JP17 · Photon D7

D7 reaches one host contact and the matching outer pad.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D7 | J17.1, JP26.5A (5), JP26.5B (5) |

## JP18 · Photon D6

D6 reaches one host contact and the matching outer pad.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D6 | J18.1, JP26.6A (6), JP26.6B (6) |

## JP19 · Photon D5

D5 reaches one host contact and the matching outer pad.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D5 | J19.1, JP26.7A (7), JP26.7B (7) |

## JP2 · Photon GND

GND reaches one host contact and the matching outer pad.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | J2.1, J16.1, JP16.1, JP25.2A (2), JP25.2B (2), JP26.4A (4), JP26.4B (4) |

## JP20 · Photon D4

D4 reaches one host contact and the matching outer pad.

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D4 | J20.1, JP26.8A (8), JP26.8B (8) |

## JP21 · Photon D3

D3 reaches one host contact and the matching outer pad.

[Highlight B40](functional_blocks.html#B40) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D3 | J21.1, JP26.9A (9), JP26.9B (9) |

## JP22 · Photon D2

D2 reaches one host contact and the matching outer pad.

[Highlight B41](functional_blocks.html#B41) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D2 | J22.1, JP26.10A (10), JP26.10B (10) |

## JP23 · Photon D1

D1 reaches one host contact and the matching outer pad.

[Highlight B42](functional_blocks.html#B42) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D1 | J23.1, JP26.11A (11), JP26.11B (11) |

## JP24 · Photon D0

D0 reaches one host contact and the matching outer pad.

[Highlight B43](functional_blocks.html#B43) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D0 | J24.1, JP26.12A (12), JP26.12B (12) |

## JP3 · Photon TX

TX reaches one host contact and the matching outer pad.

[Highlight B44](functional_blocks.html#B44) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | TX | J3.1, JP25.3A (3), JP25.3B (3) |

## JP4 · Photon RX

RX reaches one host contact and the matching outer pad.

[Highlight B45](functional_blocks.html#B45) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | RX | J4.1, JP25.4A (4), JP25.4B (4) |

## JP5 · Photon WKP

WKP reaches one host contact and the matching outer pad.

[Highlight B46](functional_blocks.html#B46) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | WKP | J5.1, JP25.5A (5), JP25.5B (5) |

## JP6 · Photon DAC

DAC reaches one host contact and the matching outer pad.

[Highlight B47](functional_blocks.html#B47) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DAC | J6.1, JP25.6A (6), JP25.6B (6) |

## JP7 · Photon A5

A5 reaches one host contact and the matching outer pad.

[Highlight B48](functional_blocks.html#B48) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A5 | J7.1, JP25.7A (7), JP25.7B (7) |

## JP8 · Photon A4

A4 reaches one host contact and the matching outer pad.

[Highlight B49](functional_blocks.html#B49) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A4 | J8.1, JP25.8A (8), JP25.8B (8) |

## JP9 · Photon A3

A3 reaches one host contact and the matching outer pad.

[Highlight B50](functional_blocks.html#B50) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A3 | J9.1, JP25.9A (9), JP25.9B (9) |
