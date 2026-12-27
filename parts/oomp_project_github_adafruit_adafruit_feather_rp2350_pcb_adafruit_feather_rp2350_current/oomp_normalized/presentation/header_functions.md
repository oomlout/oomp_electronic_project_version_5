# Adafruit Feather RP2350 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Verify controller population. The RP2350 symbol has a DNP value on X2.

## JP3 · Feather bus

SCL and SDA reach the controller. Other contacts expose GPIO, EN, VBAT and VBUS.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | D4 | X2.7 (MISO0/TX1/SDA0/PWM2A/GPIO4) |
| 10 | D5 | X2.8 (CS0/RX1/SCL0/PWM2B/GPIO5) |
| 9 | D6 | X2.9 (SCK0/CTS1/SDA1/PWM3A/GPIO6) |
| 4 | D7 | R7.1, X2.10 (MOSI0/RTS1/SCL1/PWM3B/GPIO7) |
| 8 | D9 | X2.13 (CS1/RX1/SCL0/PWM4B/GPIO9) |
| 7 | D10 | CN2.5, X2.14 (SCK1/CTS1/SDA1/PWM5A/GPIO10) |
| 6 | D11 | CN2.6, X2.15 (MOSI1/RTS1/SCL1/PWM5B/GPIO11) |
| 2 | EN | R3.1, U2.3 (EN) |
| 11 | SCL | CN2.3, CONN1.4 (SCL), R17.2, X2.5 (MOSI0/RTS0/SCL1/PWM1B/GPIO3) |
| 12 | SDA | CN2.2, CONN1.3 (SDA), R16.2, X2.4 (SCK0/CTS0/SDA1/PWM1A/GPIO2) |
| 1 | VBAT | C20.1, Q3.3 (D), SJ1.2, X1.2 |
| 3 | VBUS | CHG0.A, D4.A, Q3.1 (G), R4.2, U3.4 (VDD), X6.A4B9 (VBUS), X6.B4A9 (VBUS) |

## JP1 · Feather serial I/O

SCK, MOSI, MISO, RX and TX reach the controller. A0 to A3 share the row with reset. X2 is DNP.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 14 | 3.3V | C4.1, C5.1, C9.1, C10.1, C11.1, C12.1, C13.1, C14.1, C15.1, C16.1, C17.1, C22.1 and 22 more in the pin evidence |
| 15 | 3.3V | C4.1, C5.1, C9.1, C10.1, C11.1, C12.1, C13.1, C14.1, C15.1, C16.1, C17.1, C22.1 and 22 more in the pin evidence |
| 12 | A0 | X2.40 (GPIO26/AD0) |
| 11 | A1 | X2.41 (GPIO27/AD1) |
| 10 | A2 | X2.42 (GPIO28/AD2) |
| 9 | A3 | X2.43 (GPIO29/AD3) |
| 8 | D24 | X2.36 (GPIO24/MISO1/TX1/SDA0/PWM4A) |
| 7 | D25 | X2.37 (GPIO25/CS1/RX1/SCL0/PWM4B/) |
| 13 | GND | C1.2, C2.1, C3.1, C4.2, C5.2, C6.1, C7.1, C8.2, C9.2, C10.2, C11.2, C12.2 and 45 more in the pin evidence |
| 4 | MISO | X2.32 (MISO0/TX1/SDA0/PWM2A/GPIO20) |
| 5 | MOSI | X2.35 (MOSI0/RTS1/SCL1/PWM3B/GPIO23) |
| 1 | PSRAM_CS | R15.1, U4.1 (SSEL), X2.12 (XIP_CS1/MISO1/TX1/SDA0/PWM4A/GPIO8) |
| 3 | RX | X2.3 (CS0/RX0/SCL0/PWM0B/GPIO1) |
| 6 | SCK | X2.34 (SCK0/CTS1/SDA1/PWM3A/GPIO22) |
| 2 | TX | X2.2 (XPI_CS1/MISO0/TX0/SDA0/PWM0A/GPIO0) |
| 16 | ~{RESET} | R21.2, SW1.A (P), SW1.A' (P1), X2.26 (/RUN) |
