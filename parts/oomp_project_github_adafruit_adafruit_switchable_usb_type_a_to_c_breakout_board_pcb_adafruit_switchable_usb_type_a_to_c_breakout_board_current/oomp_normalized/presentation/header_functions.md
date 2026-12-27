# Adafruit Switchable USB Type A to C Breakout Board · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · USB A side

P_M and N_M reach X2 D+ and D-. G_M and V_M expose the return and VBUS on this side of SW1.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | G_M | SW1.1OFF, X2.GND |
| 2 | N_M | SW1.3OFF, X2.D- |
| 3 | P_M | SW1.2OFF, X2.D+ |
| 1 | V_M | SW1.4OFF, X2.VBUS |

## JP2 · USB C side

P_F and N_F reach X1 D+ and D-. G_F and V_F expose the return and VBUS on this side of SW1.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | G_F | R1.1, R2.1, SW1.1ON, X1.A1B12 (GND), X1.B1A12 (GND) |
| 2 | N_F | SW1.3ON, X1.A7 (D-), X1.B7 (D-) |
| 3 | P_F | SW1.2ON, X1.A6 (D+), X1.B6 (D+) |
| 1 | V_F | SW1.4ON, X1.A4B9 (VBUS), X1.B4A9 (VBUS) |
