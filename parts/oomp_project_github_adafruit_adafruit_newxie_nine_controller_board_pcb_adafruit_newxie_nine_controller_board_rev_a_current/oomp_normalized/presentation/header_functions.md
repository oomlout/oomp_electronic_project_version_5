# Adafruit Newxie Nine Controller Board - No Displays Included · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Verify ESP32-S3-MINI-1-N4R2 fit against the ESP32-S2-MINI-1 footprint.

## J1 · Display 1

Paired contacts carry SCK and MOSI, DC, CS1, BL1, 3.3V and ground. RCS1 pulls select up and RBL1 pulls BL down.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C3V3.1, C3V3HF0.1, CNEO0.1, CONN1.2 (V+), COUT1.1, COUT2.1, CSD0.1, CSDHF0.1, CTOUCH0.1, J2.1 (V+), J2.2 (V+), J3.1 (V+) and 37 more in the pin evidence |
| 2 | 3.3V | C3V3.1, C3V3HF0.1, CNEO0.1, CONN1.2 (V+), COUT1.1, COUT2.1, CSD0.1, CSDHF0.1, CTOUCH0.1, J2.1 (V+), J2.2 (V+), J3.1 (V+) and 37 more in the pin evidence |
| 13 | BL1 | RBL1.1, U1.44 (IO46_DEBUGOUT) |
| 14 | BL1 | RBL1.1, U1.44 (IO46_DEBUGOUT) |
| 10 | CS1 | RCS1.1, U1.37 (IO41/TDI) |
| 9 | CS1 | RCS1.1, U1.37 (IO41/TDI) |
| 11 | DC | J2.11 (DC), J2.12 (DC), J3.11 (DC), J3.12 (DC), J4.11 (DC), J4.12 (DC), J5.11 (DC), J5.12 (DC), J6.11 (DC), J6.12 (DC), J7.11 (DC), J7.12 (DC) and 5 more in the pin evidence |
| 12 | DC | J2.11 (DC), J2.12 (DC), J3.11 (DC), J3.12 (DC), J4.11 (DC), J4.12 (DC), J5.11 (DC), J5.12 (DC), J6.11 (DC), J6.12 (DC), J7.11 (DC), J7.12 (DC) and 5 more in the pin evidence |
| 3 | GND | BOOT0.1 (P), BOOT0.MT1 (MT), BOOT0.MT2 (MT), C3V3.2, C3V3HF0.2, CEN0.2, CIN0.2, CNEO0.2, CONN1.1 (GND), CONN1.MT1 (MT), COUT1.2, COUT2.2 and 92 more in the pin evidence |
| 4 | GND | BOOT0.1 (P), BOOT0.MT1 (MT), BOOT0.MT2 (MT), C3V3.2, C3V3HF0.2, CEN0.2, CIN0.2, CNEO0.2, CONN1.1 (GND), CONN1.MT1 (MT), COUT1.2, COUT2.2 and 92 more in the pin evidence |
| 7 | MOSI | J2.7 (MOSI), J2.8 (MOSI), J3.7 (MOSI), J3.8 (MOSI), J4.7 (MOSI), J4.8 (MOSI), J5.7 (MOSI), J5.8 (MOSI), U1.28 (IO33) |
| 8 | MOSI | J2.7 (MOSI), J2.8 (MOSI), J3.7 (MOSI), J3.8 (MOSI), J4.7 (MOSI), J4.8 (MOSI), J5.7 (MOSI), J5.8 (MOSI), U1.28 (IO33) |
| 5 | SCK | J2.5 (SCK), J2.6 (SCK), J3.5 (SCK), J3.6 (SCK), J4.5 (SCK), J4.6 (SCK), J5.5 (SCK), J5.6 (SCK), U1.29 (IO34) |
| 6 | SCK | J2.5 (SCK), J2.6 (SCK), J3.5 (SCK), J3.6 (SCK), J4.5 (SCK), J4.6 (SCK), J5.5 (SCK), J5.6 (SCK), U1.29 (IO34) |

## J2 · Display 2

Paired contacts carry SCK and MOSI, DC, CS2, BL2, 3.3V and ground. RCS2 pulls select up and RBL2 pulls BL down.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C3V3.1, C3V3HF0.1, CNEO0.1, CONN1.2 (V+), COUT1.1, COUT2.1, CSD0.1, CSDHF0.1, CTOUCH0.1, J1.1 (V+), J1.2 (V+), J3.1 (V+) and 37 more in the pin evidence |
| 2 | 3.3V | C3V3.1, C3V3HF0.1, CNEO0.1, CONN1.2 (V+), COUT1.1, COUT2.1, CSD0.1, CSDHF0.1, CTOUCH0.1, J1.1 (V+), J1.2 (V+), J3.1 (V+) and 37 more in the pin evidence |
| 13 | BL2 | RBL2.1, U1.41 (IO45_SPIV) |
| 14 | BL2 | RBL2.1, U1.41 (IO45_SPIV) |
| 10 | CS2 | RCS2.1, U1.30 (IO48) |
| 9 | CS2 | RCS2.1, U1.30 (IO48) |
| 11 | DC | J1.11 (DC), J1.12 (DC), J3.11 (DC), J3.12 (DC), J4.11 (DC), J4.12 (DC), J5.11 (DC), J5.12 (DC), J6.11 (DC), J6.12 (DC), J7.11 (DC), J7.12 (DC) and 5 more in the pin evidence |
| 12 | DC | J1.11 (DC), J1.12 (DC), J3.11 (DC), J3.12 (DC), J4.11 (DC), J4.12 (DC), J5.11 (DC), J5.12 (DC), J6.11 (DC), J6.12 (DC), J7.11 (DC), J7.12 (DC) and 5 more in the pin evidence |
| 3 | GND | BOOT0.1 (P), BOOT0.MT1 (MT), BOOT0.MT2 (MT), C3V3.2, C3V3HF0.2, CEN0.2, CIN0.2, CNEO0.2, CONN1.1 (GND), CONN1.MT1 (MT), COUT1.2, COUT2.2 and 92 more in the pin evidence |
| 4 | GND | BOOT0.1 (P), BOOT0.MT1 (MT), BOOT0.MT2 (MT), C3V3.2, C3V3HF0.2, CEN0.2, CIN0.2, CNEO0.2, CONN1.1 (GND), CONN1.MT1 (MT), COUT1.2, COUT2.2 and 92 more in the pin evidence |
| 7 | MOSI | J1.7 (MOSI), J1.8 (MOSI), J3.7 (MOSI), J3.8 (MOSI), J4.7 (MOSI), J4.8 (MOSI), J5.7 (MOSI), J5.8 (MOSI), U1.28 (IO33) |
| 8 | MOSI | J1.7 (MOSI), J1.8 (MOSI), J3.7 (MOSI), J3.8 (MOSI), J4.7 (MOSI), J4.8 (MOSI), J5.7 (MOSI), J5.8 (MOSI), U1.28 (IO33) |
| 5 | SCK | J1.5 (SCK), J1.6 (SCK), J3.5 (SCK), J3.6 (SCK), J4.5 (SCK), J4.6 (SCK), J5.5 (SCK), J5.6 (SCK), U1.29 (IO34) |
| 6 | SCK | J1.5 (SCK), J1.6 (SCK), J3.5 (SCK), J3.6 (SCK), J4.5 (SCK), J4.6 (SCK), J5.5 (SCK), J5.6 (SCK), U1.29 (IO34) |

## J3 · Display 3

Paired contacts carry SCK and MOSI, DC, CS3, BL3, 3.3V and ground. RCS3 pulls select up and RBL3 pulls BL down.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C3V3.1, C3V3HF0.1, CNEO0.1, CONN1.2 (V+), COUT1.1, COUT2.1, CSD0.1, CSDHF0.1, CTOUCH0.1, J1.1 (V+), J1.2 (V+), J2.1 (V+) and 37 more in the pin evidence |
| 2 | 3.3V | C3V3.1, C3V3HF0.1, CNEO0.1, CONN1.2 (V+), COUT1.1, COUT2.1, CSD0.1, CSDHF0.1, CTOUCH0.1, J1.1 (V+), J1.2 (V+), J2.1 (V+) and 37 more in the pin evidence |
| 13 | BL3 | RBL3.1, U1.18 (IO14) |
| 14 | BL3 | RBL3.1, U1.18 (IO14) |
| 10 | CS3 | RCS3.1, U1.17 (IO13) |
| 9 | CS3 | RCS3.1, U1.17 (IO13) |
| 11 | DC | J1.11 (DC), J1.12 (DC), J2.11 (DC), J2.12 (DC), J4.11 (DC), J4.12 (DC), J5.11 (DC), J5.12 (DC), J6.11 (DC), J6.12 (DC), J7.11 (DC), J7.12 (DC) and 5 more in the pin evidence |
| 12 | DC | J1.11 (DC), J1.12 (DC), J2.11 (DC), J2.12 (DC), J4.11 (DC), J4.12 (DC), J5.11 (DC), J5.12 (DC), J6.11 (DC), J6.12 (DC), J7.11 (DC), J7.12 (DC) and 5 more in the pin evidence |
| 3 | GND | BOOT0.1 (P), BOOT0.MT1 (MT), BOOT0.MT2 (MT), C3V3.2, C3V3HF0.2, CEN0.2, CIN0.2, CNEO0.2, CONN1.1 (GND), CONN1.MT1 (MT), COUT1.2, COUT2.2 and 92 more in the pin evidence |
| 4 | GND | BOOT0.1 (P), BOOT0.MT1 (MT), BOOT0.MT2 (MT), C3V3.2, C3V3HF0.2, CEN0.2, CIN0.2, CNEO0.2, CONN1.1 (GND), CONN1.MT1 (MT), COUT1.2, COUT2.2 and 92 more in the pin evidence |
| 7 | MOSI | J1.7 (MOSI), J1.8 (MOSI), J2.7 (MOSI), J2.8 (MOSI), J4.7 (MOSI), J4.8 (MOSI), J5.7 (MOSI), J5.8 (MOSI), U1.28 (IO33) |
| 8 | MOSI | J1.7 (MOSI), J1.8 (MOSI), J2.7 (MOSI), J2.8 (MOSI), J4.7 (MOSI), J4.8 (MOSI), J5.7 (MOSI), J5.8 (MOSI), U1.28 (IO33) |
| 5 | SCK | J1.5 (SCK), J1.6 (SCK), J2.5 (SCK), J2.6 (SCK), J4.5 (SCK), J4.6 (SCK), J5.5 (SCK), J5.6 (SCK), U1.29 (IO34) |
| 6 | SCK | J1.5 (SCK), J1.6 (SCK), J2.5 (SCK), J2.6 (SCK), J4.5 (SCK), J4.6 (SCK), J5.5 (SCK), J5.6 (SCK), U1.29 (IO34) |

## J4 · Display 4

Paired contacts carry SCK and MOSI, DC, CS4, BL4, 3.3V and ground. RCS4 pulls select up and RBL4 pulls BL down.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C3V3.1, C3V3HF0.1, CNEO0.1, CONN1.2 (V+), COUT1.1, COUT2.1, CSD0.1, CSDHF0.1, CTOUCH0.1, J1.1 (V+), J1.2 (V+), J2.1 (V+) and 37 more in the pin evidence |
| 2 | 3.3V | C3V3.1, C3V3HF0.1, CNEO0.1, CONN1.2 (V+), COUT1.1, COUT2.1, CSD0.1, CSDHF0.1, CTOUCH0.1, J1.1 (V+), J1.2 (V+), J2.1 (V+) and 37 more in the pin evidence |
| 13 | BL4 | RBL4.1, U1.15 (IO11) |
| 14 | BL4 | RBL4.1, U1.15 (IO11) |
| 10 | CS4 | RCS4.1, U1.16 (IO12) |
| 9 | CS4 | RCS4.1, U1.16 (IO12) |
| 11 | DC | J1.11 (DC), J1.12 (DC), J2.11 (DC), J2.12 (DC), J3.11 (DC), J3.12 (DC), J5.11 (DC), J5.12 (DC), J6.11 (DC), J6.12 (DC), J7.11 (DC), J7.12 (DC) and 5 more in the pin evidence |
| 12 | DC | J1.11 (DC), J1.12 (DC), J2.11 (DC), J2.12 (DC), J3.11 (DC), J3.12 (DC), J5.11 (DC), J5.12 (DC), J6.11 (DC), J6.12 (DC), J7.11 (DC), J7.12 (DC) and 5 more in the pin evidence |
| 3 | GND | BOOT0.1 (P), BOOT0.MT1 (MT), BOOT0.MT2 (MT), C3V3.2, C3V3HF0.2, CEN0.2, CIN0.2, CNEO0.2, CONN1.1 (GND), CONN1.MT1 (MT), COUT1.2, COUT2.2 and 92 more in the pin evidence |
| 4 | GND | BOOT0.1 (P), BOOT0.MT1 (MT), BOOT0.MT2 (MT), C3V3.2, C3V3HF0.2, CEN0.2, CIN0.2, CNEO0.2, CONN1.1 (GND), CONN1.MT1 (MT), COUT1.2, COUT2.2 and 92 more in the pin evidence |
| 7 | MOSI | J1.7 (MOSI), J1.8 (MOSI), J2.7 (MOSI), J2.8 (MOSI), J3.7 (MOSI), J3.8 (MOSI), J5.7 (MOSI), J5.8 (MOSI), U1.28 (IO33) |
| 8 | MOSI | J1.7 (MOSI), J1.8 (MOSI), J2.7 (MOSI), J2.8 (MOSI), J3.7 (MOSI), J3.8 (MOSI), J5.7 (MOSI), J5.8 (MOSI), U1.28 (IO33) |
| 5 | SCK | J1.5 (SCK), J1.6 (SCK), J2.5 (SCK), J2.6 (SCK), J3.5 (SCK), J3.6 (SCK), J5.5 (SCK), J5.6 (SCK), U1.29 (IO34) |
| 6 | SCK | J1.5 (SCK), J1.6 (SCK), J2.5 (SCK), J2.6 (SCK), J3.5 (SCK), J3.6 (SCK), J5.5 (SCK), J5.6 (SCK), U1.29 (IO34) |

## J5 · Display 5

Paired contacts carry SCK and MOSI, DC, CS5, BL5, 3.3V and ground. RCS5 pulls select up and RBL5 pulls BL down.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C3V3.1, C3V3HF0.1, CNEO0.1, CONN1.2 (V+), COUT1.1, COUT2.1, CSD0.1, CSDHF0.1, CTOUCH0.1, J1.1 (V+), J1.2 (V+), J2.1 (V+) and 37 more in the pin evidence |
| 2 | 3.3V | C3V3.1, C3V3HF0.1, CNEO0.1, CONN1.2 (V+), COUT1.1, COUT2.1, CSD0.1, CSDHF0.1, CTOUCH0.1, J1.1 (V+), J1.2 (V+), J2.1 (V+) and 37 more in the pin evidence |
| 13 | BL5 | RBL5.1, U1.13 (IO9) |
| 14 | BL5 | RBL5.1, U1.13 (IO9) |
| 10 | CS5 | RCS5.1, U1.14 (IO10) |
| 9 | CS5 | RCS5.1, U1.14 (IO10) |
| 11 | DC | J1.11 (DC), J1.12 (DC), J2.11 (DC), J2.12 (DC), J3.11 (DC), J3.12 (DC), J4.11 (DC), J4.12 (DC), J6.11 (DC), J6.12 (DC), J7.11 (DC), J7.12 (DC) and 5 more in the pin evidence |
| 12 | DC | J1.11 (DC), J1.12 (DC), J2.11 (DC), J2.12 (DC), J3.11 (DC), J3.12 (DC), J4.11 (DC), J4.12 (DC), J6.11 (DC), J6.12 (DC), J7.11 (DC), J7.12 (DC) and 5 more in the pin evidence |
| 3 | GND | BOOT0.1 (P), BOOT0.MT1 (MT), BOOT0.MT2 (MT), C3V3.2, C3V3HF0.2, CEN0.2, CIN0.2, CNEO0.2, CONN1.1 (GND), CONN1.MT1 (MT), COUT1.2, COUT2.2 and 92 more in the pin evidence |
| 4 | GND | BOOT0.1 (P), BOOT0.MT1 (MT), BOOT0.MT2 (MT), C3V3.2, C3V3HF0.2, CEN0.2, CIN0.2, CNEO0.2, CONN1.1 (GND), CONN1.MT1 (MT), COUT1.2, COUT2.2 and 92 more in the pin evidence |
| 7 | MOSI | J1.7 (MOSI), J1.8 (MOSI), J2.7 (MOSI), J2.8 (MOSI), J3.7 (MOSI), J3.8 (MOSI), J4.7 (MOSI), J4.8 (MOSI), U1.28 (IO33) |
| 8 | MOSI | J1.7 (MOSI), J1.8 (MOSI), J2.7 (MOSI), J2.8 (MOSI), J3.7 (MOSI), J3.8 (MOSI), J4.7 (MOSI), J4.8 (MOSI), U1.28 (IO33) |
| 5 | SCK | J1.5 (SCK), J1.6 (SCK), J2.5 (SCK), J2.6 (SCK), J3.5 (SCK), J3.6 (SCK), J4.5 (SCK), J4.6 (SCK), U1.29 (IO34) |
| 6 | SCK | J1.5 (SCK), J1.6 (SCK), J2.5 (SCK), J2.6 (SCK), J3.5 (SCK), J3.6 (SCK), J4.5 (SCK), J4.6 (SCK), U1.29 (IO34) |

## J6 · Display 6

Paired contacts carry SCK2 and MOSI2, DC, CS6, BL6, 3.3V and ground. RCS6 pulls select up and RBL6 pulls BL down.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C3V3.1, C3V3HF0.1, CNEO0.1, CONN1.2 (V+), COUT1.1, COUT2.1, CSD0.1, CSDHF0.1, CTOUCH0.1, J1.1 (V+), J1.2 (V+), J2.1 (V+) and 37 more in the pin evidence |
| 2 | 3.3V | C3V3.1, C3V3HF0.1, CNEO0.1, CONN1.2 (V+), COUT1.1, COUT2.1, CSD0.1, CSDHF0.1, CTOUCH0.1, J1.1 (V+), J1.2 (V+), J2.1 (V+) and 37 more in the pin evidence |
| 13 | BL6 | RBL6.1, U1.11 (IO7) |
| 14 | BL6 | RBL6.1, U1.11 (IO7) |
| 10 | CS6 | RCS6.1, U1.12 (IO8) |
| 9 | CS6 | RCS6.1, U1.12 (IO8) |
| 11 | DC | J1.11 (DC), J1.12 (DC), J2.11 (DC), J2.12 (DC), J3.11 (DC), J3.12 (DC), J4.11 (DC), J4.12 (DC), J5.11 (DC), J5.12 (DC), J7.11 (DC), J7.12 (DC) and 5 more in the pin evidence |
| 12 | DC | J1.11 (DC), J1.12 (DC), J2.11 (DC), J2.12 (DC), J3.11 (DC), J3.12 (DC), J4.11 (DC), J4.12 (DC), J5.11 (DC), J5.12 (DC), J7.11 (DC), J7.12 (DC) and 5 more in the pin evidence |
| 3 | GND | BOOT0.1 (P), BOOT0.MT1 (MT), BOOT0.MT2 (MT), C3V3.2, C3V3HF0.2, CEN0.2, CIN0.2, CNEO0.2, CONN1.1 (GND), CONN1.MT1 (MT), COUT1.2, COUT2.2 and 92 more in the pin evidence |
| 4 | GND | BOOT0.1 (P), BOOT0.MT1 (MT), BOOT0.MT2 (MT), C3V3.2, C3V3HF0.2, CEN0.2, CIN0.2, CNEO0.2, CONN1.1 (GND), CONN1.MT1 (MT), COUT1.2, COUT2.2 and 92 more in the pin evidence |
| 7 | MOSI2 | J7.7 (MOSI), J7.8 (MOSI), J8.7 (MOSI), J8.8 (MOSI), J9.7 (MOSI), J9.8 (MOSI), U1.21 (IO17/DAC1) |
| 8 | MOSI2 | J7.7 (MOSI), J7.8 (MOSI), J8.7 (MOSI), J8.8 (MOSI), J9.7 (MOSI), J9.8 (MOSI), U1.21 (IO17/DAC1) |
| 5 | SCK2 | J7.5 (SCK), J7.6 (SCK), J8.5 (SCK), J8.6 (SCK), J9.5 (SCK), J9.6 (SCK), U1.20 (IO16) |
| 6 | SCK2 | J7.5 (SCK), J7.6 (SCK), J8.5 (SCK), J8.6 (SCK), J9.5 (SCK), J9.6 (SCK), U1.20 (IO16) |

## J7 · Display 7

Paired contacts carry SCK2 and MOSI2, DC, CS7, BL7, 3.3V and ground. RCS7 pulls select up and RBL7 pulls BL down.

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C3V3.1, C3V3HF0.1, CNEO0.1, CONN1.2 (V+), COUT1.1, COUT2.1, CSD0.1, CSDHF0.1, CTOUCH0.1, J1.1 (V+), J1.2 (V+), J2.1 (V+) and 37 more in the pin evidence |
| 2 | 3.3V | C3V3.1, C3V3HF0.1, CNEO0.1, CONN1.2 (V+), COUT1.1, COUT2.1, CSD0.1, CSDHF0.1, CTOUCH0.1, J1.1 (V+), J1.2 (V+), J2.1 (V+) and 37 more in the pin evidence |
| 13 | BL7 | RBL7.1, U1.9 (IO5) |
| 14 | BL7 | RBL7.1, U1.9 (IO5) |
| 10 | CS7 | RCS7.1, U1.10 (IO6) |
| 9 | CS7 | RCS7.1, U1.10 (IO6) |
| 11 | DC | J1.11 (DC), J1.12 (DC), J2.11 (DC), J2.12 (DC), J3.11 (DC), J3.12 (DC), J4.11 (DC), J4.12 (DC), J5.11 (DC), J5.12 (DC), J6.11 (DC), J6.12 (DC) and 5 more in the pin evidence |
| 12 | DC | J1.11 (DC), J1.12 (DC), J2.11 (DC), J2.12 (DC), J3.11 (DC), J3.12 (DC), J4.11 (DC), J4.12 (DC), J5.11 (DC), J5.12 (DC), J6.11 (DC), J6.12 (DC) and 5 more in the pin evidence |
| 3 | GND | BOOT0.1 (P), BOOT0.MT1 (MT), BOOT0.MT2 (MT), C3V3.2, C3V3HF0.2, CEN0.2, CIN0.2, CNEO0.2, CONN1.1 (GND), CONN1.MT1 (MT), COUT1.2, COUT2.2 and 92 more in the pin evidence |
| 4 | GND | BOOT0.1 (P), BOOT0.MT1 (MT), BOOT0.MT2 (MT), C3V3.2, C3V3HF0.2, CEN0.2, CIN0.2, CNEO0.2, CONN1.1 (GND), CONN1.MT1 (MT), COUT1.2, COUT2.2 and 92 more in the pin evidence |
| 7 | MOSI2 | J6.7 (MOSI), J6.8 (MOSI), J8.7 (MOSI), J8.8 (MOSI), J9.7 (MOSI), J9.8 (MOSI), U1.21 (IO17/DAC1) |
| 8 | MOSI2 | J6.7 (MOSI), J6.8 (MOSI), J8.7 (MOSI), J8.8 (MOSI), J9.7 (MOSI), J9.8 (MOSI), U1.21 (IO17/DAC1) |
| 5 | SCK2 | J6.5 (SCK), J6.6 (SCK), J8.5 (SCK), J8.6 (SCK), J9.5 (SCK), J9.6 (SCK), U1.20 (IO16) |
| 6 | SCK2 | J6.5 (SCK), J6.6 (SCK), J8.5 (SCK), J8.6 (SCK), J9.5 (SCK), J9.6 (SCK), U1.20 (IO16) |

## J8 · Display 8

Paired contacts carry SCK2 and MOSI2, DC, CS8, BL8, 3.3V and ground. RCS8 pulls select up and RBL8 pulls BL down.

[Highlight B40](functional_blocks.html#B40) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C3V3.1, C3V3HF0.1, CNEO0.1, CONN1.2 (V+), COUT1.1, COUT2.1, CSD0.1, CSDHF0.1, CTOUCH0.1, J1.1 (V+), J1.2 (V+), J2.1 (V+) and 37 more in the pin evidence |
| 2 | 3.3V | C3V3.1, C3V3HF0.1, CNEO0.1, CONN1.2 (V+), COUT1.1, COUT2.1, CSD0.1, CSDHF0.1, CTOUCH0.1, J1.1 (V+), J1.2 (V+), J2.1 (V+) and 37 more in the pin evidence |
| 13 | BL8 | RBL8.1, U1.7 (IO3) |
| 14 | BL8 | RBL8.1, U1.7 (IO3) |
| 10 | CS8 | RCS8.1, U1.8 (IO4) |
| 9 | CS8 | RCS8.1, U1.8 (IO4) |
| 11 | DC | J1.11 (DC), J1.12 (DC), J2.11 (DC), J2.12 (DC), J3.11 (DC), J3.12 (DC), J4.11 (DC), J4.12 (DC), J5.11 (DC), J5.12 (DC), J6.11 (DC), J6.12 (DC) and 5 more in the pin evidence |
| 12 | DC | J1.11 (DC), J1.12 (DC), J2.11 (DC), J2.12 (DC), J3.11 (DC), J3.12 (DC), J4.11 (DC), J4.12 (DC), J5.11 (DC), J5.12 (DC), J6.11 (DC), J6.12 (DC) and 5 more in the pin evidence |
| 3 | GND | BOOT0.1 (P), BOOT0.MT1 (MT), BOOT0.MT2 (MT), C3V3.2, C3V3HF0.2, CEN0.2, CIN0.2, CNEO0.2, CONN1.1 (GND), CONN1.MT1 (MT), COUT1.2, COUT2.2 and 92 more in the pin evidence |
| 4 | GND | BOOT0.1 (P), BOOT0.MT1 (MT), BOOT0.MT2 (MT), C3V3.2, C3V3HF0.2, CEN0.2, CIN0.2, CNEO0.2, CONN1.1 (GND), CONN1.MT1 (MT), COUT1.2, COUT2.2 and 92 more in the pin evidence |
| 7 | MOSI2 | J6.7 (MOSI), J6.8 (MOSI), J7.7 (MOSI), J7.8 (MOSI), J9.7 (MOSI), J9.8 (MOSI), U1.21 (IO17/DAC1) |
| 8 | MOSI2 | J6.7 (MOSI), J6.8 (MOSI), J7.7 (MOSI), J7.8 (MOSI), J9.7 (MOSI), J9.8 (MOSI), U1.21 (IO17/DAC1) |
| 5 | SCK2 | J6.5 (SCK), J6.6 (SCK), J7.5 (SCK), J7.6 (SCK), J9.5 (SCK), J9.6 (SCK), U1.20 (IO16) |
| 6 | SCK2 | J6.5 (SCK), J6.6 (SCK), J7.5 (SCK), J7.6 (SCK), J9.5 (SCK), J9.6 (SCK), U1.20 (IO16) |

## J9 · Display 9

Paired contacts carry SCK2 and MOSI2, DC, CS9, BL9, 3.3V and ground. RCS9 pulls select up and RBL9 pulls BL down.

[Highlight B41](functional_blocks.html#B41) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C3V3.1, C3V3HF0.1, CNEO0.1, CONN1.2 (V+), COUT1.1, COUT2.1, CSD0.1, CSDHF0.1, CTOUCH0.1, J1.1 (V+), J1.2 (V+), J2.1 (V+) and 37 more in the pin evidence |
| 2 | 3.3V | C3V3.1, C3V3HF0.1, CNEO0.1, CONN1.2 (V+), COUT1.1, COUT2.1, CSD0.1, CSDHF0.1, CTOUCH0.1, J1.1 (V+), J1.2 (V+), J2.1 (V+) and 37 more in the pin evidence |
| 13 | BL9 | RBL9.1, U1.5 (IO1) |
| 14 | BL9 | RBL9.1, U1.5 (IO1) |
| 10 | CS9 | RCS9.1, U1.6 (IO2) |
| 9 | CS9 | RCS9.1, U1.6 (IO2) |
| 11 | DC | J1.11 (DC), J1.12 (DC), J2.11 (DC), J2.12 (DC), J3.11 (DC), J3.12 (DC), J4.11 (DC), J4.12 (DC), J5.11 (DC), J5.12 (DC), J6.11 (DC), J6.12 (DC) and 5 more in the pin evidence |
| 12 | DC | J1.11 (DC), J1.12 (DC), J2.11 (DC), J2.12 (DC), J3.11 (DC), J3.12 (DC), J4.11 (DC), J4.12 (DC), J5.11 (DC), J5.12 (DC), J6.11 (DC), J6.12 (DC) and 5 more in the pin evidence |
| 3 | GND | BOOT0.1 (P), BOOT0.MT1 (MT), BOOT0.MT2 (MT), C3V3.2, C3V3HF0.2, CEN0.2, CIN0.2, CNEO0.2, CONN1.1 (GND), CONN1.MT1 (MT), COUT1.2, COUT2.2 and 92 more in the pin evidence |
| 4 | GND | BOOT0.1 (P), BOOT0.MT1 (MT), BOOT0.MT2 (MT), C3V3.2, C3V3HF0.2, CEN0.2, CIN0.2, CNEO0.2, CONN1.1 (GND), CONN1.MT1 (MT), COUT1.2, COUT2.2 and 92 more in the pin evidence |
| 7 | MOSI2 | J6.7 (MOSI), J6.8 (MOSI), J7.7 (MOSI), J7.8 (MOSI), J8.7 (MOSI), J8.8 (MOSI), U1.21 (IO17/DAC1) |
| 8 | MOSI2 | J6.7 (MOSI), J6.8 (MOSI), J7.7 (MOSI), J7.8 (MOSI), J8.7 (MOSI), J8.8 (MOSI), U1.21 (IO17/DAC1) |
| 5 | SCK2 | J6.5 (SCK), J6.6 (SCK), J7.5 (SCK), J7.6 (SCK), J8.5 (SCK), J8.6 (SCK), U1.20 (IO16) |
| 6 | SCK2 | J6.5 (SCK), J6.6 (SCK), J7.5 (SCK), J7.6 (SCK), J8.5 (SCK), J8.6 (SCK), U1.20 (IO16) |
