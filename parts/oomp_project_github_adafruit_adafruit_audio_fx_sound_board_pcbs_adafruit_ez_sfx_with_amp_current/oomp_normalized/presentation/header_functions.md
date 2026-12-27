# Adafruit EZ SFX with Amp · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** U3 specifies TS2012 on an AUDIOAMP_TPA2012D2 symbol. Confirm the fitted WQFN20 variant and pinout.

## CONTROL0 · Serial and audio

RX_5V reaches RX via D2. TX is direct. L_AC and R_AC also feed U3. CS selects flash. GPIO, PWRBUTTON and rails share this row.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | CS | R12.2 (1), U1.1 (SSEL), U2.22 (XCS/GPIO1_0) |
| 11 | GND | C3.2, C4.2, C6.1, C7.1, C8.1, C9.1, C11.2, C12.2, C13.1, C14.2, C15.1, C18.1 and 27 more in the pin evidence |
| 14 | GND | C3.2, C4.2, C6.1, C7.1, C8.1, C9.1, C11.2, C12.2, C13.1, C14.2, C15.1, C18.1 and 27 more in the pin evidence |
| 2 | GND | C3.2, C4.2, C6.1, C7.1, C8.1, C9.1, C11.2, C12.2, C13.1, C14.2, C15.1, C18.1 and 27 more in the pin evidence |
| 7 | GPIO0_11 | R11.1, U2.20 (NFWR/GPIO0_11) |
| 8 | GPIO0_13 | R12.3 (1), U2.17 (NFALE/GPIO0_13) |
| 9 | GPIO0_14 | R12.1, U2.21 (CS2/GPIO0_14) |
| 13 | L_AC | C1.1, U3.20 (INL+) |
| 4 | PWRBUTTON | C10.1, R2.8 (2), U2.37 (PWRBTN) |
| 6 | RX_5V | D2.C |
| 12 | R_AC | C2.1, U3.16 (INR+) |
| 5 | TX | U2.26 (TX/GPIO1_4) |
| 3 | VBUS | D4.A, X1.VBUS |
| 1 | VIN | D3.A, X2.2 |

## GPIO1 · Trigger inputs

GPIO0_0 through GPIO0_10 reach U2 and R9 to R11. GPIO0_12 drives the LED branch. RST also reaches R2.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C3.2, C4.2, C6.1, C7.1, C8.1, C9.1, C11.2, C12.2, C13.1, C14.2, C15.1, C18.1 and 29 more in the pin evidence |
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
