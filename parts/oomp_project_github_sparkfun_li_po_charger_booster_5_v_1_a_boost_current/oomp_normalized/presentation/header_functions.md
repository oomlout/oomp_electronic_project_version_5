# Boost · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Verify R4 and R7 marked 750K and 1.125M against 750OHM symbols and the 1.125k schematic note.

## J6 · Control and status

Use the control or status pins · Exposes EN · connects to JP1 NC / U$3 SPARKFUN-POWERIC_PAM2401

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | EN | JP1.1, U$3.2 (EN) |

## J5 · Boost converter output

VCC reaches the PAM2401 OUT pin and GND provides the return.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.2, J3.2, R1.1, R3.1, R6.1, U$3.4 (AGND), U$3.8 (PGND) |
| 1 | VCC | C1.1, C2.1, D3.A, JP4.2, R4.2, U$3.7 (OUT) |

## J3 · Supply link and return

Pin 1 connects only to J7 pin 1. Pin 2 is GND. A path to VBATT depends on external wiring.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.2, J5.2, R1.1, R3.1, R6.1, U$3.4 (AGND), U$3.8 (PGND) |
| 1 | Net-(J3-Pad1) | J7.1 |

## J7 · Battery link contacts

One pin reaches J3 pin 1 and the other reaches VBATT. No fitted link is assumed.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(J3-Pad1) | J3.1 |
| 2 | VBATT | C3.1, JP1.2, L1.P$1 (1), U$3.3 (VIN) |
