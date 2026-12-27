# Spark Fun Micro Mod Function Board Blues Notecarrier · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · Auxiliary serial

AUX_RX is MCU_TX. AUX_TX is MCU_RX. Check AUX_EN before use.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | AUX_EN | D3.A, J6.56 (AUX_EN), Q6.3 (D) |
| 3 | AUX_RX/MCU_TX | J2.6 (DFU_FC_RX), J6.58 (AUX_RX) |
| 2 | AUX_TX/MCU_RX | J2.4 (DFU_FC_TX), J6.60 (AUX_TX) |
| 1 | GND | AUX_EN_LED0.1, C1.2, C2.2, C3.-, C4.-, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D4.2 and 49 more in the pin evidence |
