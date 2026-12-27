# Adafruit ADS1115 16 Bit I2 C ADC · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes ADDR, AIN0, AIN1, AIN2, AIN3, ALERT, SCL and more · connects to R1 10K / R2 10K

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | ADDR | R3.1, U1.1 (ADDR) |
| 4 | AIN0 | U1.4 (AIN0) |
| 3 | AIN1 | U1.5 (AIN1) |
| 2 | AIN2 | U1.6 (AIN2) |
| 1 | AIN3 | U1.7 (AIN3) |
| 5 | ALERT | R4.2, U1.2 (ALERT) |
| 10 | Net-(C2-P$1) | C2.1 (P$1), FB1.1 (P$1) |
| 9 | Net-(C2-P$2) | C2.2 (P$2), FB2.1 (P$1) |
| 8 | SCL | R1.2, U1.10 (SCL) |
| 7 | SDA | R2.2, U1.9 (SDA) |
