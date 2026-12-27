# Adafruit Fruit Jam · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm U2 AP2112K versus LP2985, D3 1N4148 versus Schottky, and U9 ESP32-C6-MINI fit on ESP32-PICO-MINI lands.

## ESP_BOOT0 · ESP boot tap

I2S_ESP_IRQ reaches both X4 and U9. Verify boot state before driving this contact.

[Highlight B57](functional_blocks.html#B57) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | I2S_ESP_IRQ | X4.23 (MOSI0/RTS1/SCL1/PWM3B/GPIO23), R27.1, U4.32 (GPIO1), U9.23 (IO9/BOOT9) |

## JP1 · USB host pair

USBH_D+ and USBH_D- join X4 and the upstream port on X6. This pair omits power.

[Highlight B58](functional_blocks.html#B58) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | USBH_D+ | X4.78 (CS0/RX0/SCL0/PWM0B/GPIO1), X6.15 (D+U) |
| 2 | USBH_D- | X4.79 (SCK0/CTS0/SDA1/PWM1A/GPIO2), X6.14 (D-U) |

## JP3 · Expansion socket

SPI and I2C join X4. D8/TX1 and D9/RX1 share the ESP path via R28 on receive. D+3 and D-3 reach X6. Check rail and reset pins.

[Highlight B59](functional_blocks.html#B59) · Physical role `connector/header/expansion`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 29 | 3.3V | C2.1, C3.2, C6.2, C10.1, C11.1, C12.1, C13.1, C17.1, C18.1, C19.1, C20.1, C21.1 and 58 more in the pin evidence |
| 3 | 3.3V | C2.1, C3.2, C6.2, C10.1, C11.1, C12.1, C13.1, C17.1, C18.1, C19.1, C20.1, C21.1 and 58 more in the pin evidence |
| 30 | 3.3V | C2.1, C3.2, C6.2, C10.1, C11.1, C12.1, C13.1, C17.1, C18.1, C19.1, C20.1, C21.1 and 58 more in the pin evidence |
| 4 | 3.3V | C2.1, C3.2, C6.2, C10.1, C11.1, C12.1, C13.1, C17.1, C18.1, C19.1, C20.1, C21.1 and 58 more in the pin evidence |
| 1 | 5.0V | C5.2, C7.1, C44.1, Q3.3 (D), SJ1.3, U2.1 (IN), U2.3 (ON/~{OFF}), U5.1 (IN), U5.3 (EN), C35.2, C38.1, R1.1 and 6 more in the pin evidence |
| 2 | 5.0V | C5.2, C7.1, C44.1, Q3.3 (D), SJ1.3, U2.1 (IN), U2.3 (ON/~{OFF}), U5.1 (IN), U5.3 (EN), C35.2, C38.1, R1.1 and 6 more in the pin evidence |
| 31 | 5.0V | C5.2, C7.1, C44.1, Q3.3 (D), SJ1.3, U2.1 (IN), U2.3 (ON/~{OFF}), U5.1 (IN), U5.3 (EN), C35.2, C38.1, R1.1 and 6 more in the pin evidence |
| 32 | 5.0V | C5.2, C7.1, C44.1, Q3.3 (D), SJ1.3, U2.1 (IN), U2.3 (ON/~{OFF}), U5.1 (IN), U5.3 (EN), C35.2, C38.1, R1.1 and 6 more in the pin evidence |
| 25 | A1 | X4.52 (GPIO41/ADC1/CS1/TX1/SCL0/PWM8B) |
| 23 | A2 | X4.53 (GPIO42/ADC2/SCK1/CTS1/SDA1/PWM9A) |
| 21 | A3 | X4.54 (GPIO43/ADC3/MOSI1/RTS1/SCL1/PWM9B) |
| 19 | A4 | X4.55 (GPIO44/ADC4/MISO1/TX0/SDA0/PWM10A) |
| 17 | A5 | X4.56 (GPIO45/ADC5/CS1/RX0/SCL0/PWM10B) |
| 16 | D+3 | X6.8 (D+3) |
| 14 | D-3 | X6.7 (D-3) |
| 15 | D6 | X4.3 (SCK0/CTS1/SDA1/PWM3A/GPIO6) |
| 13 | D7 | X4.4 (MOSI0/RTS1/SCL1/PWM3B/GPIO7) |
| 11 | D8/TX1 | X4.6 (XIP_CS1/MISO1/TX1/SDA0/PWM4A/GPIO8), U9.30 (RXD0) |
| 9 | D9/RX1 | X4.7 (CS1/RX1/SCL0/PWM4B/GPIO9), R28.1 |
| 7 | D10 | X4.8 (SCK1/CTS1/SDA1/PWM5A/GPIO10) |
| 27 | GND | BTN0.A (P), BTN0.A' (P1), BTN2.B (S), BTN2.B' (S1), BTN3.B (S), BTN3.B' (S1), C1.2, C2.2, C3.1, C4.2, C5.1, C6.1 and 144 more in the pin evidence |
| 28 | GND | BTN0.A (P), BTN0.A' (P1), BTN2.B (S), BTN2.B' (S1), BTN3.B (S), BTN3.B' (S1), C1.2, C2.2, C3.1, C4.2, C5.1, C6.1 and 144 more in the pin evidence |
| 5 | GND | BTN0.A (P), BTN0.A' (P1), BTN2.B (S), BTN2.B' (S1), BTN3.B (S), BTN3.B' (S1), C1.2, C2.2, C3.1, C4.2, C5.1, C6.1 and 144 more in the pin evidence |
| 6 | GND | BTN0.A (P), BTN0.A' (P1), BTN2.B (S), BTN2.B' (S1), BTN3.B (S), BTN3.B' (S1), C1.2, C2.2, C3.1, C4.2, C5.1, C6.1 and 144 more in the pin evidence |
| 20 | MISO | X4.36 (MISO1/TX0/SDA0/PWM6A/GPIO28), IC1.4 (Y) |
| 18 | MOSI | X4.39 (MOSI1/RTS0/SCL1/PWM7B/GPIO31), U9.27 (IO21) |
| 24 | PERIPH_RST | X4.22 (SCK0/CTS1/SDA1/PWM3A/GPIO22), R7.1, R13.1, U4.31 (~{RESET}), U9.8 (EN) |
| 22 | SCK | X4.38 (SCK1/CTS0/SDA1/PWM7A/GPIO30), U9.28 (IO22) |
| 8 | SCL | CONN1.4 (SCL), X4.21 (CS0/RX1/SCL0/PWM2B/GPIO21), Q2.1 (S), R15.4 (1), U4.10 (SCL) |
| 10 | SDA | CONN1.3 (SDA), X4.20 (MISO0/TX1/SDA0/PWM2A/GPIO20), Q2.4 (S), R15.2 (1), U4.9 (SDA) |
| 12 | USBBOOT/BUTTON1 | BTN0.B (S), BTN0.B' (S1), D3.C, TP1.P$1, X4.77 (XPI_CS1/MISO0/TX0/SDA0/PWM0A/GPIO0) |
| 26 | !RESET | R21.2, SW1.B (S), SW1.B' (S1), X4.35 (/RUN) |
