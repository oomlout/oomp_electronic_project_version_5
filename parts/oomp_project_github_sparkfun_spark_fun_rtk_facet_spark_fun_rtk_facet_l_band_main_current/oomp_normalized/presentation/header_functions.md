# Spark Fun RTK Facet L Band Main · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm U8 population. The NEO option requires USB2513 or higher per the drawing.

## J3 · Receiver return

Ground contact shared with U3 and J2.

[Highlight B94](functional_blocks.html#B94) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C2.2, C3.2, C4.2, C5.1, C6.2, C7.1, C8.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 133 more in the pin evidence |

## J14 · ESP32 enable

ESP32_EN reaches U5 alongside ground. The line also appears on J9.

[Highlight B95](functional_blocks.html#B95) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ESP32_EN | C12.1, J9.10 (~{RESET}), Q2.3 (C), R20.1, U5.3 (EN) |
| 2 | GND | C2.2, C3.2, C4.2, C5.1, C6.2, C7.1, C8.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 133 more in the pin evidence |

## J4 · Pulse output

ZED_PPS_STAT reaches U3 through R49 and also joins U1. The second pin carries 3.3V.

[Highlight B96](functional_blocks.html#B96) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, C7.2, C8.1, C25.1, C26.2, J1.2, J8.3, J8.4, J10.3, J10.4, J18.5, J18.6 and 11 more in the pin evidence |
| 2 | ZED_PPS_STAT | R49.2, U1.14 (X1) |

## J9 · ESP32 JTAG

MTDI, MTCK, MTMS and MTDO reach U5. Power control and radio reset share the debug lines. Check ESP32_EN.

[Highlight B97](functional_blocks.html#B97) · Physical role `connector/header/jtag`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | ESP32_EN | C12.1, J14.1, Q2.3 (C), R20.1, U5.3 (EN) |
| 1 | ESP_3V3 | C4.1, C5.2, C10.1, C11.1, C13.1, C14.1, R20.2, R34.2, U2.5 (OUT), U5.2 (3V3), U6.16 (VCC), U6.4 (V3) and 7 more in the pin evidence |
| 8 | ESP_12/MTDI | U5.14 (POCI2/IOA12) |
| 4 | ESP_13/POWER_CTRL/MTCK | U5.16 (PICO2/IOA13), D4.A, R22.1, R24.2 |
| 2 | ESP_14/PERIPHERAL_POWER/MTMS | U5.13 (SCK2/IOA14), U12.3 (EN) |
| 6 | ESP_15/MTDO/RADIO_~{RESET} | J10.5, U5.23 (CS2/IOA15) |
| 3 | GND | C2.2, C3.2, C4.2, C5.1, C6.2, C7.1, C8.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 130 more in the pin evidence |
| 5 | GND | C2.2, C3.2, C4.2, C5.1, C6.2, C7.1, C8.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 130 more in the pin evidence |
| 7 | GND | C2.2, C3.2, C4.2, C5.1, C6.2, C7.1, C8.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 130 more in the pin evidence |
| 9 | GND | C2.2, C3.2, C4.2, C5.1, C6.2, C7.1, C8.2, C10.2, C11.2, C12.2, C13.2, C14.2 and 130 more in the pin evidence |
