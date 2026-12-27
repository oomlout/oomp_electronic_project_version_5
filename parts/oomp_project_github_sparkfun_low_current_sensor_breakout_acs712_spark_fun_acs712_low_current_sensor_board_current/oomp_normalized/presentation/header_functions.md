# Spark Fun ACS712 Low Current Sensor Board · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · Current path IP+

Single contact on U1 IP+ pins 1/2, shared by JP1 and JP4.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | IP+ | JP1.1, U1.1 (IP+), U1.2 (IP+) |

## JP5 · Current path IP−

Single contact on U1 IP− pins 3/4, shared by JP2 and JP5.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | IP- | JP2.1, U1.3 (IP-), U1.4 (IP-) |

## JP1 · Current path IP+

Single contact on U1 IP+ pins 1/2, shared by JP1 and JP4.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | IP+ | JP4.1, U1.1 (IP+), U1.2 (IP+) |

## JP2 · Current path IP−

Single contact on U1 IP− pins 3/4, shared by JP2 and JP5.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | IP- | JP5.1, U1.3 (IP-), U1.4 (IP-) |

## JP3 · Amplified current output

Pin 2 is VO at U2 OUT after gain and offset adjustment. Pins 1 and 3 are 5V and GND.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | C3.1, C4.2, R4.3 (CW), U1.8 (VCC), U2.5 (V+) |
| 3 | GND | C2.2, C3.2, C4.1, C5.2, R4.1 (CCW), U1.5 (GND), U2.2 (V-) |
| 2 | VO | C1.1, R1.1, U2.1 (OUT) |
