# Qwiic MP3 Trigger · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · Trigger bus

SCL and SDA join U4 and J2/J4. JP9 supplies the 2.2k pull-ups when bridged.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, C16.1, J2.2, J4.2, J7.2, JP8.2, JP9.2, R3.2, R8.2, R10.2, U1.6 (VDD), U2.5 (VDDLDO) and 2 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C4.2, C5.1, C9.2, C16.2, D1.C, J1.CD1 (SHIELD), J1.GND, J2.1, J4.1, J7.6 and 31 more in the pin evidence |
| 4 | SCL | J2.4, J4.4, J7.3, R2.1, U4.9 ((SCL/SCK/A4)4) |
| 3 | SDA | J2.3, J4.3, J7.4, R6.1, U4.7 ((RX/SDA/MOSI/A6)~{6}) |

## J10 · Reset

RST reaches U4, J7 and the R8 pull-up.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{RST} | J7.5, R8.1, U4.4 ((~{RESET})11) |

## J5 · Interrupt

U4 INT has a 10k pull to 3.3V through JP8 if closed.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{INT} | R7.1, U4.6 ((A7)~{7}) |

## J11 · Trigger returns

Four ground contacts beside the trigger inputs.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C4.2, C5.1, C9.2, C16.2, D1.C, J1.CD1 (SHIELD), J1.GND, J2.1, J3.1 (GND), J4.1 and 28 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C4.2, C5.1, C9.2, C16.2, D1.C, J1.CD1 (SHIELD), J1.GND, J2.1, J3.1 (GND), J4.1 and 28 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C4.2, C5.1, C9.2, C16.2, D1.C, J1.CD1 (SHIELD), J1.GND, J2.1, J3.1 (GND), J4.1 and 28 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C4.2, C5.1, C9.2, C16.2, D1.C, J1.CD1 (SHIELD), J1.GND, J2.1, J3.1 (GND), J4.1 and 28 more in the pin evidence |

## J12 · Audio triggers

TRIGGER1 to TRIGGER4 reach U4. TRIGGER1 shares the ISP MISO pin.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | TRIGGER1 | J7.1, U4.8 ((TX/MISO/A5)~{5}) |
| 3 | TRIGGER2 | U4.2 ((XTAL1)10) |
| 2 | TRIGGER3 | U4.5 ((INT0)~{8}) |
| 1 | TRIGGER4 | U4.10 ((A3)3) |

## JP10 · Line outputs

C3 and C6 couple VOUTL and VOUTR to AC-L and AC-R, also on J8.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | AC-L | C3.2, J8.RING1 |
| 2 | AC-R | C6.2, J8.TIP |
| 1 | GND | C1.2, C2.2, C4.2, C5.1, C9.2, C16.2, D1.C, J1.CD1 (SHIELD), J1.GND, J2.1, J3.1 (GND), J4.1 and 31 more in the pin evidence |

## JP12 · Speaker pair

OUT+ and OUT- share J9 and the U1 bridge outputs.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | OUT+ | J9.P1 (1), J9.P3 (1), U1.5 (OUT+) |
| 2 | OUT- | J9.P2 (2), J9.P4 (2), U1.8 (OUT-) |
