# femtobuck · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · LED load contacts

OUT+ and OUT- expose the driver output pair for the LED load.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | OUT+ | C1.1, CH1.2, R1.1, R2.2, U1.4 (SET) |
| 2 | OUT- | C1.2, CH1.1, L1.2 |

## JP1 · LED driver supply and control

VIN and GND supply the driver. CTRL_CH1 controls channel 1.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | CTRL_CH1 | U1.3 (CTRL) |
| 1 | GND | C2.2, U1.2 (GND) |
| 3 | GND | C2.2, U1.2 (GND) |
| 2 | VIN | C2.1, D1.C, R2.1, SJ2.1, U1.5 (VIN) |
