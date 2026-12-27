# Brain Machine · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** missing pad -0.1 · split or absent net GND at -0.1 · terminal difference GND [('-0', '1'), ('HYPHEN0', '1')] · Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. · PCB electrical contacts without schematic membership · Binary Eagle. Confirm the HYPHEN0 and -0 ground aliases and source topology.

## HYPHEN0 · Ground access

Connect the common return · Exposes GND

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | -0.1, C1.-, C2.-, IC1.4 (GND), ISP0.6 (GND), L-0.1, ON/OFF0.3 (P), ON/OFF0.4 (P1), R-0.1, X1.1 |

## +0 · Power rails

Exposes VCC

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VCC | IC1.8 (VCC), ISP0.2 (VCC) |

## -0 · Ground access

Connect the common return · Exposes GND

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.-, C2.-, IC1.4 (GND), ISP0.6 (GND), L-0.1, ON/OFF0.3 (P), ON/OFF0.4 (P1), R-0.1, X1.1, HYPHEN0.1 |

## L+0 · Left light drive

R4 connects the left positive contact to PB3.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | LEYE+ | R4.2 |

## L-0 · Ground access

Connect the common return · Exposes GND

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | -0.1, C1.-, C2.-, IC1.4 (GND), ISP0.6 (GND), ON/OFF0.3 (P), ON/OFF0.4 (P1), R-0.1, X1.1, HYPHEN0.1 |

## R+0 · Right light drive

R3 connects the right positive contact to the SCK line shared with ISP.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(R+0-Pad1) | R3.2 |

## R-0 · Ground access

Connect the common return · Exposes GND

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | -0.1, C1.-, C2.-, IC1.4 (GND), ISP0.6 (GND), L-0.1, ON/OFF0.3 (P), ON/OFF0.4 (P1), X1.1, HYPHEN0.1 |
