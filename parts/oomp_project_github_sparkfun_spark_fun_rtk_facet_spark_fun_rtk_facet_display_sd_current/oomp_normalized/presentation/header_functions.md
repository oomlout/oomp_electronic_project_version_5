# Spark Fun RTK Facet Display SD · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Original PCB has zones but no routed segments or vias. U1.11–13 are unassigned despite separate RESET and D/C networks. Recover routed CAD and verify the intended panel connections.

## J3 · OLED bus

ESP_21/SDA feeds D1 and D2. ESP_22/SCL reaches D0. Pins 1–2 are GND and 3.3V.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C4.1, C6.1, C16.1, J1.3 (Pin_3), J1.4 (Pin_4), J2.4 (VDD), R2.2, R3.1, R4.1, U1.6 (VBAT), U1.8 (VDD), U1.9 (BS1) |
| 3 | ESP_21/SDA | U1.17 (D1/MOSI), U1.18 (D2) |
| 4 | ESP_22/SCL | U1.16 (D0/SCK) |
| 1 | GND | C1.2, C4.2, C5.2, C6.2, C7.2, C16.2, J1.1 (Pin_1), J2.10 (SHIELD), J2.6 (VSS), J4.6 (Pin_6), JP3.1 (A), R1.2 and 6 more in the pin evidence |
