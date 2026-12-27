# Adafruit EZ SFX with Headphone · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## CONTROL0 · Playback and audio

L_AC/R_AC via C1/C2. TX direct, RX via D2. CS reaches flash. GPIO 11/13/14, PWRBUTTON, VIN, VBUS.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | CS | R12.2 (1), U1.1 (SSEL), U2.22 (XCS/GPIO1_0) |
| 11 | GND | C3.2, C6.1, C7.1, C8.1, C9.1, C11.2, C12.2, GPIO1.1, LED4.C, R2.1, U1.4 (VSS), U2.18 (DGND) and 18 more in the pin evidence |
| 14 | GND | C3.2, C6.1, C7.1, C8.1, C9.1, C11.2, C12.2, GPIO1.1, LED4.C, R2.1, U1.4 (VSS), U2.18 (DGND) and 18 more in the pin evidence |
| 2 | GND | C3.2, C6.1, C7.1, C8.1, C9.1, C11.2, C12.2, GPIO1.1, LED4.C, R2.1, U1.4 (VSS), U2.18 (DGND) and 18 more in the pin evidence |
| 7 | GPIO0_11 | R11.1, U2.20 (NFWR/GPIO0_11) |
| 8 | GPIO0_13 | R12.3 (1), U2.17 (NFALE/GPIO0_13) |
| 9 | GPIO0_14 | R12.1, U2.21 (CS2/GPIO0_14) |
| 13 | L_AC | C1.1, X3.2-TIP (RING3) |
| 4 | PWRBUTTON | C10.1, R2.8 (2), U2.37 (PWRBTN) |
| 6 | RX_5V | D2.C |
| 12 | R_AC | C2.1, X3.3-OUTER_SLEEVE (RING2) |
| 5 | TX | U2.26 (TX/GPIO1_4) |
| 3 | VBUS | D4.A, X1.VBUS |
| 1 | VIN | D3.A, X2.2 |

## GPIO1 · Playback GPIO

GPIO0_12 reaches R8 and GREEN0. RST reaches XRESET. Other GPIO contacts expose 0–10.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C3.2, C6.1, C7.1, C8.1, C9.1, C11.2, C12.2, CONTROL0.11, CONTROL0.14, CONTROL0.2, LED4.C, R2.1 and 20 more in the pin evidence |
| 13 | GPIO0_0 | R9.4 (1), U2.2 (NFDIO0/GPIO0_0) |
| 12 | GPIO0_1 | R9.3 (1), U2.3 (NFDIO1/GPIO0_1) |
| 11 | GPIO0_2 | R9.2 (1), U2.4 (NFDIO2/GPIO0_2) |
| 10 | GPIO0_3 | R9.1, U2.5 (NFDIO3/GPIO0_3) |
| 9 | GPIO0_4 | R10.4 (1), U2.9 (NFDIO4/GPIO0_4) |
| 8 | GPIO0_5 | R10.3 (1), U2.10 (NFDIO5/GPIO0_5) |
| 7 | GPIO0_6 | R10.2 (1), U2.11 (NFDIO6/GPIO0_6) |
| 6 | GPIO0_7 | R10.1, U2.12 (NFDIO7/GPIO0_7) |
| 5 | GPIO0_8 | R11.3 (1), U2.13 (NFRDY/GPIO0_8) |
| 4 | GPIO0_9 | R11.4 (1), U2.14 (NFRD/GPIO0_9) |
| 3 | GPIO0_10 | R11.2 (1), U2.15 (NFCE/GPIO0_10) |
| 2 | GPIO0_12 | R8.2, U2.16 (NFCLE/GPIO0_12) |
| 14 | RST | R2.5 (2), U2.1 (XRESET) |
