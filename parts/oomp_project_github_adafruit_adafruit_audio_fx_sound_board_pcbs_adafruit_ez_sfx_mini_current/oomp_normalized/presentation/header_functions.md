# Adafruit EZ SFX Mini · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Playback GPIO

GPIO0_12 reaches R8 and GREEN0. RST reaches XRESET. Other GPIO contacts expose 0–7.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C3.2, C6.1, C7.1, C8.1, C9.1, C11.2, C12.2, JP2.11, JP2.2, JP2.8, LED4.C, R2.1 and 18 more in the pin evidence |
| 10 | GPIO0_0 | R9.4 (1), U2.2 (NFDIO0/GPIO0_0) |
| 9 | GPIO0_1 | R9.3 (1), U2.3 (NFDIO1/GPIO0_1) |
| 8 | GPIO0_2 | R9.2 (1), U2.4 (NFDIO2/GPIO0_2) |
| 7 | GPIO0_3 | R9.1, U2.5 (NFDIO3/GPIO0_3) |
| 6 | GPIO0_4 | R10.4 (1), U2.9 (NFDIO4/GPIO0_4) |
| 5 | GPIO0_5 | R10.3 (1), U2.10 (NFDIO5/GPIO0_5) |
| 4 | GPIO0_6 | R10.2 (1), U2.11 (NFDIO6/GPIO0_6) |
| 3 | GPIO0_7 | R10.1, U2.12 (NFDIO7/GPIO0_7) |
| 2 | GPIO0_12 | R8.2, U2.16 (NFCLE/GPIO0_12) |
| 11 | RST | R2.5 (2), U2.1 (XRESET) |

## JP2 · Playback and audio

L_AC/R_AC via C1/C2. TX direct, RX via D2. CS reaches flash. GPIO 11, VIN and VBUS.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | CS | R11.1, U1.1 (SSEL), U2.22 (XCS/GPIO1_0) |
| 11 | GND | C3.2, C6.1, C7.1, C8.1, C9.1, C11.2, C12.2, JP1.1, LED4.C, R2.1, U1.4 (VSS), U2.18 (DGND) and 16 more in the pin evidence |
| 2 | GND | C3.2, C6.1, C7.1, C8.1, C9.1, C11.2, C12.2, JP1.1, LED4.C, R2.1, U1.4 (VSS), U2.18 (DGND) and 16 more in the pin evidence |
| 8 | GND | C3.2, C6.1, C7.1, C8.1, C9.1, C11.2, C12.2, JP1.1, LED4.C, R2.1, U1.4 (VSS), U2.18 (DGND) and 16 more in the pin evidence |
| 6 | GPIO0_11 | R11.3 (1), U2.20 (NFWR/GPIO0_11) |
| 10 | L_AC | C1.1 |
| 5 | RX_5V | D2.C |
| 9 | R_AC | C2.1 |
| 4 | TX | U2.26 (TX/GPIO1_4) |
| 3 | VBUS | D4.A, X1.VBUS |
| 1 | VIN | D3.A, X2.2 |
