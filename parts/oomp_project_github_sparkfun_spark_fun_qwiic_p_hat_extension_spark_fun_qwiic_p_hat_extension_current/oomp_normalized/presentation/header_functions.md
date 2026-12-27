# Spark Fun Qwiic p HAT Extension · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Pi pass-through rows

Both rows carry GPIO, SDA, SCL, COPI, CIPO, SCLK, TXO, RXI and supply rails.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/host/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 27 | 0/ID_SD | J1.27 (ID_SD/GP0) |
| 28 | 1/ID_SC | J1.28 (ID_SC/GP1) |
| 3 | 2/SDA | J1.3 (SDA/GP2), J3.3, J5.3 |
| 1 | 3.3V | J1.1 (3.3V), J1.17 (3.3V), J3.2, J5.2 |
| 17 | 3.3V | J1.1 (3.3V), J1.17 (3.3V), J3.2, J5.2 |
| 5 | 3/SCL | J1.5 (SCL/GP3\), J3.4, J5.4 |
| 2 | 5V | J1.2 (5V), J1.4 (5V) |
| 4 | 5V | J1.2 (5V), J1.4 (5V) |
| 26 | 7/CE1 | J1.26 (CE1/GP7) |
| 24 | 8/CE0 | J1.24 (CE0/GP8) |
| 21 | 9/CIPO | J1.21 (CIPO/GP9) |
| 19 | 10/COPI | J1.19 (COPI/GP10) |
| 23 | 11/SCLK | J1.23 (SCLK/GP11) |
| 32 | 12/PWM0 | J1.32 (PWM0/GP12) |
| 33 | 13/PWM1 | J1.33 (PWM1/GP13) |
| 8 | 14/TXO | J1.8 (TXO/GP14) |
| 10 | 15/RXI | J1.10 (RXI/GP15) |
| 12 | 18/PCM_CLK | J1.12 (PCM_CLK/GP18) |
| 35 | 19/PCM_FS | J1.35 (PCM_FS/GP19) |
| 38 | 20/PCM_DIN | J1.38 (PCM_DIN/GP20) |
| 40 | 21/PCM_DOUT | J1.40 (PCM_DOUT/GP21) |
| 14 | GND | J1.14 (GND), J1.20 (GND), J1.25 (GND), J1.30 (GND), J1.34 (GND), J1.39 (GND), J1.6 (GND), J1.9 (GND), J3.1, J5.1 |
| 20 | GND | J1.14 (GND), J1.20 (GND), J1.25 (GND), J1.30 (GND), J1.34 (GND), J1.39 (GND), J1.6 (GND), J1.9 (GND), J3.1, J5.1 |
| 25 | GND | J1.14 (GND), J1.20 (GND), J1.25 (GND), J1.30 (GND), J1.34 (GND), J1.39 (GND), J1.6 (GND), J1.9 (GND), J3.1, J5.1 |
| 30 | GND | J1.14 (GND), J1.20 (GND), J1.25 (GND), J1.30 (GND), J1.34 (GND), J1.39 (GND), J1.6 (GND), J1.9 (GND), J3.1, J5.1 |
| 34 | GND | J1.14 (GND), J1.20 (GND), J1.25 (GND), J1.30 (GND), J1.34 (GND), J1.39 (GND), J1.6 (GND), J1.9 (GND), J3.1, J5.1 |
| 39 | GND | J1.14 (GND), J1.20 (GND), J1.25 (GND), J1.30 (GND), J1.34 (GND), J1.39 (GND), J1.6 (GND), J1.9 (GND), J3.1, J5.1 |
| 6 | GND | J1.14 (GND), J1.20 (GND), J1.25 (GND), J1.30 (GND), J1.34 (GND), J1.39 (GND), J1.6 (GND), J1.9 (GND), J3.1, J5.1 |
| 9 | GND | J1.14 (GND), J1.20 (GND), J1.25 (GND), J1.30 (GND), J1.34 (GND), J1.39 (GND), J1.6 (GND), J1.9 (GND), J3.1, J5.1 |
| 7 | GP4 | J1.7 (GP4) |
| 29 | GP5 | J1.29 (GP5) |
| 31 | GP6 | J1.31 (GP6) |
| 36 | GP16 | J1.36 (GP16) |
| 11 | GP17 | J1.11 (GP17) |
| 15 | GP22 | J1.15 (GP22) |
| 16 | GP23 | J1.16 (GP23) |
| 18 | GP24 | J1.18 (GP24) |
| 22 | GP25 | J1.22 (GP25) |
| 37 | GP26 | J1.37 (GP26) |
| 13 | GP27 | J1.13 (GP27) |

## J1 · Pi pass-through rows

Both rows carry GPIO, SDA, SCL, COPI, CIPO, SCLK, TXO, RXI and supply rails.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/host/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 27 | 0/ID_SD | J2.27 (ID_SD/GP0) |
| 28 | 1/ID_SC | J2.28 (ID_SC/GP1) |
| 3 | 2/SDA | J2.3 (SDA/GP2), J3.3, J5.3 |
| 1 | 3.3V | J2.1 (3.3V), J2.17 (3.3V), J3.2, J5.2 |
| 17 | 3.3V | J2.1 (3.3V), J2.17 (3.3V), J3.2, J5.2 |
| 5 | 3/SCL | J2.5 (SCL/GP3\), J3.4, J5.4 |
| 2 | 5V | J2.2 (5V), J2.4 (5V) |
| 4 | 5V | J2.2 (5V), J2.4 (5V) |
| 26 | 7/CE1 | J2.26 (CE1/GP7) |
| 24 | 8/CE0 | J2.24 (CE0/GP8) |
| 21 | 9/CIPO | J2.21 (CIPO/GP9) |
| 19 | 10/COPI | J2.19 (COPI/GP10) |
| 23 | 11/SCLK | J2.23 (SCLK/GP11) |
| 32 | 12/PWM0 | J2.32 (PWM0/GP12) |
| 33 | 13/PWM1 | J2.33 (PWM1/GP13) |
| 8 | 14/TXO | J2.8 (TXO/GP14) |
| 10 | 15/RXI | J2.10 (RXI/GP15) |
| 12 | 18/PCM_CLK | J2.12 (PCM_CLK/GP18) |
| 35 | 19/PCM_FS | J2.35 (PCM_FS/GP19) |
| 38 | 20/PCM_DIN | J2.38 (PCM_DIN/GP20) |
| 40 | 21/PCM_DOUT | J2.40 (PCM_DOUT/GP21) |
| 14 | GND | J2.14 (GND), J2.20 (GND), J2.25 (GND), J2.30 (GND), J2.34 (GND), J2.39 (GND), J2.6 (GND), J2.9 (GND), J3.1, J5.1 |
| 20 | GND | J2.14 (GND), J2.20 (GND), J2.25 (GND), J2.30 (GND), J2.34 (GND), J2.39 (GND), J2.6 (GND), J2.9 (GND), J3.1, J5.1 |
| 25 | GND | J2.14 (GND), J2.20 (GND), J2.25 (GND), J2.30 (GND), J2.34 (GND), J2.39 (GND), J2.6 (GND), J2.9 (GND), J3.1, J5.1 |
| 30 | GND | J2.14 (GND), J2.20 (GND), J2.25 (GND), J2.30 (GND), J2.34 (GND), J2.39 (GND), J2.6 (GND), J2.9 (GND), J3.1, J5.1 |
| 34 | GND | J2.14 (GND), J2.20 (GND), J2.25 (GND), J2.30 (GND), J2.34 (GND), J2.39 (GND), J2.6 (GND), J2.9 (GND), J3.1, J5.1 |
| 39 | GND | J2.14 (GND), J2.20 (GND), J2.25 (GND), J2.30 (GND), J2.34 (GND), J2.39 (GND), J2.6 (GND), J2.9 (GND), J3.1, J5.1 |
| 6 | GND | J2.14 (GND), J2.20 (GND), J2.25 (GND), J2.30 (GND), J2.34 (GND), J2.39 (GND), J2.6 (GND), J2.9 (GND), J3.1, J5.1 |
| 9 | GND | J2.14 (GND), J2.20 (GND), J2.25 (GND), J2.30 (GND), J2.34 (GND), J2.39 (GND), J2.6 (GND), J2.9 (GND), J3.1, J5.1 |
| 7 | GP4 | J2.7 (GP4) |
| 29 | GP5 | J2.29 (GP5) |
| 31 | GP6 | J2.31 (GP6) |
| 36 | GP16 | J2.36 (GP16) |
| 11 | GP17 | J2.11 (GP17) |
| 15 | GP22 | J2.15 (GP22) |
| 16 | GP23 | J2.16 (GP23) |
| 18 | GP24 | J2.18 (GP24) |
| 22 | GP25 | J2.22 (GP25) |
| 37 | GP26 | J2.37 (GP26) |
| 13 | GP27 | J2.13 (GP27) |
