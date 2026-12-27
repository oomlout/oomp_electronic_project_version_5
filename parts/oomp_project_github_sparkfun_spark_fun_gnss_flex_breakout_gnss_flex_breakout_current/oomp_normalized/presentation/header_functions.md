# GNSS Flex Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · GNSS timing row

PPS1/2, EVENT_A/B, PVT and RTK status and I2C repeat J11. CH342_EN controls both switches. Check supply selection.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C2.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, C13.1, C14.1, D1.3 (K2) and 21 more in the pin evidence |
| 6 | 3V3_EN | R3.1, U4.5 (EN) |
| 8 | 5V | VOUT1.1 (A), VOUT2.1 (A), C15.1, C16.1, C19.1, C20.1, JP1.2 (B), R3.2, U1.1 (VIN), U1.3 (EN), U4.8 (VIN) |
| 5 | CH342_EN | CH342_EN.1.2 (B), R5.1, U3.12 (4E), U3.13 (1E), U3.5 (2E), U3.6 (3E), U5.12 (4E), U5.13 (1E), U5.5 (2E), U5.6 (3E) |
| 13 | EVENT_A | J11.6 (Pin_6), D8.5 (K4) |
| 12 | EVENT_B | J11.8 (Pin_8), D8.1 (K1) |
| 1 | GND | C1.2, C2.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2 and 60 more in the pin evidence |
| 15 | PPS1 | J11.2 (Pin_2), PPS1.2 (B), D7.1 (K1), D7.5 (K4) |
| 14 | PPS2 | J11.4 (Pin_4), D7.3 (K2), D7.4 (K3) |
| 11 | PVT_LED | J11.9 (Pin_9), PVT1.2 (B), D8.3 (K2) |
| 10 | RTK_LED | J11.7 (Pin_7), RTK1.2 (B), D8.4 (K3) |
| 4 | SCL | J11.13 (Pin_13), D15.3 (K2), D15.4 (K3), D16.3 (K2), J13.4 (Pin_4), J14.4 (Pin_4), R9.1 |
| 3 | SDA | J11.11 (Pin_11), D15.1 (K1), D15.5 (K4), D16.4 (K3), J13.5 (Pin_5), J14.3 (Pin_3), R8.2 |
| 7 | VBACKUP | J11.5 (Pin_5), VBACKUP.1.2 (B) |
| 9 | VIN | D19.2 (A) |

## J4 · GNSS serial row

Four serial pairs and three handshake pairs join J12. Verify U3 and U5 enable and JST access on J5 and J13.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C2.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, C13.1, C14.1, D1.3 (K2) and 21 more in the pin evidence |
| 7 | CTS1 | J12.14 (Pin_14), U3.9 (3Z), D13.4 (K3) |
| 11 | CTS2 | J12.7 (Pin_7), U5.9 (3Z), D12.4 (K3), D14.3 (K2), J5.4 (Pin_4) |
| 15 | CTS3 | J12.4 (Pin_4), D10.4 (K3) |
| 1 | GND | C1.2, C2.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2 and 59 more in the pin evidence |
| 19 | GND | C1.2, C2.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2 and 59 more in the pin evidence |
| 18 | ID | J12.2 (Pin_2) |
| 6 | RTS1 | J12.17 (Pin_17), U3.10 (4Z), D13.3 (K2) |
| 10 | RTS2 | J12.9 (Pin_9), U5.10 (4Z), D12.3 (K2), D14.4 (K3), J5.5 (Pin_5) |
| 14 | RTS3 | J12.5 (Pin_5), D10.3 (K2) |
| 4 | RX1 | J12.19 (Pin_19), U3.2 (1Z), D13.5 (K4), D16.5 (K4), J13.2 (Pin_2) |
| 8 | RX2 | J12.12 (Pin_12), U5.2 (1Z), D12.5 (K4), D14.1 (K1), J5.3 (Pin_3) |
| 12 | RX3 | J12.8 (Pin_8), D10.5 (K4) |
| 16 | RX4 | J12.13 (Pin_13), D11.1 (K1), D11.5 (K4) |
| 5 | TX1 | J12.15 (Pin_15), U3.3 (2Z), D13.1 (K1), D16.1 (K1), J13.3 (Pin_3) |
| 9 | TX2 | J12.10 (Pin_10), U5.3 (2Z), D12.1 (K1), D14.5 (K4), J5.2 (Pin_2) |
| 13 | TX3 | J12.6 (Pin_6), D10.1 (K1) |
| 17 | TX4 | J12.11 (Pin_11), D11.3 (K2), D11.4 (K3) |
| 3 | ~{RESET} | J12.16 (Pin_16) |

## J12 · GNSS right row

Four TX/RX pairs repeat J4. Channels 1 and 2 reach CH342 through U3 and U5. Check reset and ID.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C2.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, C13.1, C14.1, D1.3 (K2) and 20 more in the pin evidence |
| 20 | 3.3V | C1.1, C2.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, C13.1, C14.1, D1.3 (K2) and 20 more in the pin evidence |
| 14 | CTS1 | U3.9 (3Z), D13.4 (K3), J4.7 (Pin_7) |
| 7 | CTS2 | U5.9 (3Z), D12.4 (K3), D14.3 (K2), J4.11 (Pin_11), J5.4 (Pin_4) |
| 4 | CTS3 | D10.4 (K3), J4.15 (Pin_15) |
| 18 | GND | C1.2, C2.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2 and 59 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2 and 59 more in the pin evidence |
| 2 | ID | J4.18 (Pin_18) |
| 17 | RTS1 | U3.10 (4Z), D13.3 (K2), J4.6 (Pin_6) |
| 9 | RTS2 | U5.10 (4Z), D12.3 (K2), D14.4 (K3), J4.10 (Pin_10), J5.5 (Pin_5) |
| 5 | RTS3 | D10.3 (K2), J4.14 (Pin_14) |
| 19 | RX1 | U3.2 (1Z), D13.5 (K4), D16.5 (K4), J4.4 (Pin_4), J13.2 (Pin_2) |
| 12 | RX2 | U5.2 (1Z), D12.5 (K4), D14.1 (K1), J4.8 (Pin_8), J5.3 (Pin_3) |
| 8 | RX3 | D10.5 (K4), J4.12 (Pin_12) |
| 13 | RX4 | D11.1 (K1), D11.5 (K4), J4.16 (Pin_16) |
| 15 | TX1 | U3.3 (2Z), D13.1 (K1), D16.1 (K1), J4.5 (Pin_5), J13.3 (Pin_3) |
| 10 | TX2 | U5.3 (2Z), D12.1 (K1), D14.5 (K4), J4.9 (Pin_9), J5.2 (Pin_2) |
| 6 | TX3 | D10.1 (K1), J4.13 (Pin_13) |
| 11 | TX4 | D11.3 (K2), D11.4 (K3), J4.17 (Pin_17) |
| 16 | ~{RESET} | J4.3 (Pin_3) |

## J11 · GNSS left row

J10 reaches USB1 via TR2. SD clock, command, DAT0 and DAT3 join J1. I2C, events and PPS share J3. Verify VBACKUP.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header/gnss`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C2.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, C13.1, C14.1, D1.3 (K2) and 20 more in the pin evidence |
| 20 | 3.3V | C1.1, C2.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, C13.1, C14.1, D1.3 (K2) and 20 more in the pin evidence |
| 6 | EVENT_A | D8.5 (K4), J3.13 (Pin_13) |
| 8 | EVENT_B | D8.1 (K1), J3.12 (Pin_12) |
| 18 | GND | C1.2, C2.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2 and 59 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2 and 59 more in the pin evidence |
| 2 | PPS1 | PPS1.2 (B), D7.1 (K1), D7.5 (K4), J3.15 (Pin_15) |
| 4 | PPS2 | D7.3 (K2), D7.4 (K3), J3.14 (Pin_14) |
| 9 | PVT_LED | PVT1.2 (B), D8.3 (K2), J3.11 (Pin_11) |
| 7 | RTK_LED | RTK1.2 (B), D8.4 (K3), J3.10 (Pin_10) |
| 13 | SCL | D15.3 (K2), D15.4 (K3), D16.3 (K2), J3.4 (Pin_4), J13.4 (Pin_4), J14.4 (Pin_4), R9.1 |
| 11 | SDA | D15.1 (K1), D15.5 (K4), D16.4 (K3), J3.3 (Pin_3), J13.5 (Pin_5), J14.3 (Pin_3), R8.2 |
| 12 | SD_CLK | D1.1 (K1), J1.5 (CLK/SCK) |
| 10 | SD_CMD | D1.4 (K3), J1.3 (CMD/SDI), R2.1 |
| 14 | SD_DAT0 | D1.5 (K4), J1.7 (DAT0/SDO), R1.1 |
| 16 | SD_DAT3 | J1.2 (DAT3/~{CS}), R4.1 |
| 17 | USB1_D+ | TR2.4 |
| 15 | USB1_D- | TR2.2 |
| 5 | VBACKUP | J3.7 (Pin_7), VBACKUP.1.2 (B) |
| 19 | VUSB1 | D21.5 (VCC), J10.VBUS, D18.2 (A) |
