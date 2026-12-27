# sparkfun photon redboard · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Spare module pins

SPARE1 through SPARE6 repeat the six corresponding U1 contacts.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | SPARE1 | U1.40 (GPIO1(PB0)) |
| 5 | SPARE2 | U1.41 (GPIO2(PB1)) |
| 4 | SPARE3 | U1.42 (GPIO3(PC0)) |
| 3 | SPARE4 | U1.44 (GPIO6(PC4)) |
| 2 | SPARE5 | U1.47 (GPIO9(PC13)) |
| 1 | SPARE6 | U1.48 (GPIO12(PC1)) |

## JP4 · Battery access

Access the battery connections · Exposes GND, VBAT

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2 and 43 more in the pin evidence |
| 2 | VBAT | C5.1, C6.1, U1.38 (VBAT_MICRO) |
