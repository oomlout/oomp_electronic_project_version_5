# Sat Uplink · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · GPS and PIC rails

The 1.8V-GPS, 3.3V, 3V-GPS and 3V-PIC outputs share a ground contact.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 1.8V-GPS | C8.1, C10.2, C12.A (+), U2.5 (OUT), U4.1.8V-GPS |
| 5 | 3.3V | C2.A (+), C3.1, C4.2, R1.2, U1.5 (OUT), U2.1 (IN), U2.3 (EN), U3.1 (VCC), U4.3.3V@1 (3.3V), U4.3.3V@2 (3.3V), U4.3.3V@3 (3.3V), U4.3.3V@4 (3.3V) and 2 more in the pin evidence |
| 4 | 3V-GPS | C5.1, C6.A (+), C7.2, U4.3V-GPS, U6.5 (OUT) |
| 3 | 3V-PIC | C13.1, C14.A (+), C15.2, U4.3VPIC (3V-PIC), U7.5 (OUT) |
| 1 | GND | C1.C (-), C2.C (-), C3.2, C4.1, C5.2, C6.C (-), C7.1, C8.2, C9.2, C10.1, C11.2, C12.C (-) and 22 more in the pin evidence |

## JP8 · Satellite UART and control

SPOT-RX-5V and SPOT-TX-3V accompany ON-5V, PWRCTL, 5V and ground.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | 5V | C1.A (+), U1.1 (IN), U5.5V, U6.1 (IN), U7.1 (IN) |
| 1 | GND | C1.C (-), C2.C (-), C3.2, C4.1, C5.2, C6.C (-), C7.1, C8.2, C9.2, C10.1, C11.2, C12.C (-) and 22 more in the pin evidence |
| 4 | PWRCTL | R2.2, U1.3 (EN), U5.D5 (*D5), U6.3 (EN), U7.3 (EN) |
| 2 | SPOT-RX-5V | U3.7 (3A), U5.D3 (*D3) |
| 3 | SPOT-TX-3V | U4.BT-RX, U5.D2 |
| 5 | ~{ON-5V} | U3.3 (1A), U5.D4 |
