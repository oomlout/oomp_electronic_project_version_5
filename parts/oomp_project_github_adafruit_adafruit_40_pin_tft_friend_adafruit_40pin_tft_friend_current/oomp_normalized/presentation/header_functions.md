# Adafruit 40pin TFT friend · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## TOUCH0 · Touch electrodes

XL, XR, YD and YU reach J1 directly.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | XL | J1.39 (MS) |
| 4 | XR | J1.37 (MS) |
| 3 | YD | J1.38 (MS) |
| 1 | YU | J1.40 (MS) |

## CONTROL0 · RGB timing

DE, HSYNC, VSYNC and ON/OFF reach J1 directly. Pin 5 reaches CLK through R5.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DE | J1.34 (MS) |
| 6 | GND | C1.2, C2.2, C6.2, C7.2, C8.2, J1.29 (MS), J1.3 (MS), J1.36 (MS), JP1.5, R7.1, SJ1.1, SJ2.1 and 3 more in the pin evidence |
| 3 | HSYNC | J1.32 (MS) |
| 5 | Net-(CONTROL0-Pad5) | R5.2 |
| 4 | ON/OFF | J1.31 (MS) |
| 2 | VSYNC | J1.33 (MS) |

## JP1 · Panel and backlight power

VIN feeds U2 and U3. PWM controls U3. +3V3, +24V, LEDK and GND also reach this row.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +3V3 | J1.4 (MS), U2.5 (OUT) |
| 3 | +24V | C2.1, C8.1, D1.C, D2.C, J1.2 (MS) |
| 5 | GND | C1.2, C2.2, C6.2, C7.2, C8.2, CONTROL0.6, J1.29 (MS), J1.3 (MS), J1.36 (MS), R7.1, SJ1.1, SJ2.1 and 3 more in the pin evidence |
| 4 | LEDK | C1.1, D1.A, J1.1 (MSV), R2.2, R3.2, R4.2, R7.2, U3.3 (FB) |
| 2 | PWM | R1.1, U3.4 (SHDN) |
| 6 | VIN | C6.1, C7.1, L1.P$1 (1), R1.2, U2.1 (IN), U2.3 (EN), U3.5 (VIN) |

## BLUE0 · Blue data

B0 to B7 connect directly to the eight blue contacts of J1.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | B0 | J1.21 (MS) |
| 7 | B1 | J1.22 (MS) |
| 6 | B2 | J1.23 (MS) |
| 5 | B3 | J1.24 (MS) |
| 4 | B4 | J1.25 (MS) |
| 3 | B5 | J1.26 (MS) |
| 2 | B6 | J1.27 (MS) |
| 1 | B7 | J1.28 (MS) |

## GREEN0 · Green data

G0 to G7 connect directly to the eight green contacts of J1.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | G0 | J1.13 (MS) |
| 7 | G1 | J1.14 (MS) |
| 6 | G2 | J1.15 (MS) |
| 5 | G3 | J1.16 (MS) |
| 4 | G4 | J1.17 (MS) |
| 3 | G5 | J1.18 (MS) |
| 2 | G6 | J1.19 (MS) |
| 1 | G7 | J1.20 (MS) |

## RED0 · Red data

R0 to R7 connect directly to the eight red contacts of J1.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | R0 | J1.5 (MS) |
| 7 | R1 | J1.6 (MS) |
| 6 | R2 | J1.7 (MS) |
| 5 | R3 | J1.8 (MS) |
| 4 | R4 | J1.9 (MS) |
| 3 | R5 | J1.10 (MS) |
| 2 | R6 | J1.11 (MS) |
| 1 | R7 | J1.12 (MS) |
