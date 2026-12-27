# Spark Fun Cypress USBUART BOB · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · USB data

Access the USB data pair · Exposes D+, D- · connects to J1 MICROB / U1 CY7C65213

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D+ | J1.D+1 (D+), U1.15 (USBDP) |
| 2 | D- | J1.D-1 (D-), U1.16 (USBDM) |

## J4 · UART serial

Connect serial transmit and receive lines · Exposes 3.3V, 5V, CTS, DCD, DSR, DTR, GND and more · connects to U1 CY7C65213 / J3 FTDI_BASICPTH

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | 3.3V | J5.11, JP1.1, R1.2, U2.5 (OUT) |
| 12 | 5V | C3.1, C4.1, D4.C, J1.VBUS1 (VCC), J5.12, JP1.3, U1.20 (VCC), U2.1 (IN), U2.3 (EN) |
| 1 | CTS | J3.CTS (5), U1.11 (CTS) |
| 2 | DCD | U1.10 (DCD) |
| 3 | DSR | U1.9 (DSR) |
| 6 | DTR | C7.1, C8.1, D3.C, D5.A, J3.DTR (1), U1.2 (DTR) |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, D3.A, D4.A, J1.GND1 (GND), J3.GND (6), J5.9 and 4 more in the pin evidence |
| 4 | RI | U1.6 (RI) |
| 5 | RTS | U1.3 (RTS) |
| 7 | RXD | J3.RXI (2), U1.5 (RXD) |
| 8 | TXD | J3.TXO (3), U1.1 (TXD) |
| 10 | VCCIO | C5.1, C6.1, C8.2, D5.C, J3.VCC (4), J5.10, JP1.2, JP2.1, R3.2, R4.2, U1.4 (VCCIO) |

## J5 · Digital I/O

Connect external digital inputs or outputs · Exposes 3.3V, 5V, GND, GPIO0, GPIO1, GPIO2, GPIO3 and more · connects to U1 CY7C65213

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | 3.3V | J4.11, JP1.1, R1.2, U2.5 (OUT) |
| 12 | 5V | C3.1, C4.1, D4.C, J1.VBUS1 (VCC), J4.12, JP1.3, U1.20 (VCC), U2.1 (IN), U2.3 (EN) |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, D3.A, D4.A, J1.GND1 (GND), J3.GND (6), J4.9 and 4 more in the pin evidence |
| 1 | GPIO0 | D1.C, U1.23 (TXLED) |
| 2 | GPIO1 | D2.C, U1.22 (RXLED) |
| 3 | GPIO2 | U1.13 (TXDEN) |
| 4 | GPIO3 | U1.14 (PWREN) |
| 5 | GPIO4 | U1.12 (SLEEP) |
| 6 | GPIO5 | U1.8 (GPIO5) |
| 7 | GPIO6 | U1.27 (OSCI) |
| 8 | GPIO7 | U1.28 (OSCO) |
| 10 | VCCIO | C5.1, C6.1, C8.2, D5.C, J3.VCC (4), J4.10, JP1.2, JP2.1, R3.2, R4.2, U1.4 (VCCIO) |
