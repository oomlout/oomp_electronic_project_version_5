# Adafruit Feather RP2040 Prop Maker · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Feather bus

SCL and SDA reach the controller. Other contacts expose GPIO, EN, VBAT and VBUS.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | D5 | IC1.7 (GPIO5) |
| 9 | D6 | IC1.8 (GPIO6) |
| 8 | D9 | IC1.12 (GPIO9) |
| 7 | D10 | IC1.13 (GPIO10) |
| 6 | D11 | IC1.14 (GPIO11) |
| 5 | D12 | IC1.15 (GPIO12) |
| 4 | D13 | IC1.16 (GPIO13), R7.1 |
| 2 | EN | R3.1, U2.3 (EN) |
| 11 | SCL | CONN1.4 (SCL), IC1.5 (GPIO3), IC4.4 (SCL), R14.2 |
| 12 | SDA | CONN1.3 (SDA), IC1.4 (GPIO2), IC4.6 (SDA), R15.2 |
| 1 | VBAT | C20.1, CHG_EN0.2, Q3.3 (D), X1.2 |
| 3 | VBUS | CHG0.A, D4.A, Q3.1 (G), R4.2, U3.4 (VDD), X6.A4B9 (VBUS), X6.B4A9 (VBUS) |

## SERVO0 · Servo connection

SERVO reaches IC1. Q1 switches V+ with a common ground.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.1, C3.1, C4.2, C5.2, C6.1, C7.1, C8.2, C9.2, C10.2, C11.2, C12.2 and 49 more in the pin evidence |
| 1 | SERVO | IC1.31 (GPIO20) |
| 2 | V+ | C16.1, C19.1, GAIN0.3, IC2.5 (VCC), OUTPUTS0.3, Q1.3 (D), R18.2, U4.7 (VDD), U4.8 (VDD) |

## JP1 · Feather serial I/O

SCK, MOSI, MISO, RX and TX reach the controller. A0 to A3 share the row with reset. 

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 14 | +3V3 | C4.1, C5.1, C9.1, C10.1, C11.1, C12.1, C13.1, C14.1, C15.1, C17.1, CONN1.2 (V+), IC1.1 (IOVDD) and 21 more in the pin evidence |
| 15 | +3V3 | C4.1, C5.1, C9.1, C10.1, C11.1, C12.1, C13.1, C14.1, C15.1, C17.1, CONN1.2 (V+), IC1.1 (IOVDD) and 21 more in the pin evidence |
| 12 | A0 | IC1.38 (GPIO26/AD0) |
| 11 | A1 | IC1.39 (GPIO27/AD1) |
| 10 | A2 | IC1.40 (GPIO28/AD2) |
| 9 | A3 | IC1.41 (GPIO29/AD3) |
| 1 | D4 | IC1.6 (GPIO4), LED1.1 (DI) |
| 8 | D24 | IC1.36 (GPIO24) |
| 7 | D25 | IC1.37 (GPIO25) |
| 13 | GND | C1.2, C2.1, C3.1, C4.2, C5.2, C6.1, C7.1, C8.2, C9.2, C10.2, C11.2, C12.2 and 49 more in the pin evidence |
| 4 | MISO | IC1.11 (GPIO8) |
| 5 | MOSI | IC1.18 (GPIO15) |
| 3 | RX | IC1.3 (GPIO1) |
| 6 | SCK | IC1.17 (GPIO14) |
| 2 | TX | IC1.2 (GPIO0) |
| 16 | ~{RESET} | IC1.26 (/RUN), R1.2, SW1.A (P), SW1.A' (P1) |

## OUTPUTS0 · Prop outputs

VO+ and VO- come from U4. PIXELOUT passes R19. BUTTON, switched V+ and GND share the row.

[Highlight B40](functional_blocks.html#B40) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | BUTTON | IC1.30 (GPIO19) |
| 2 | GND | C1.2, C2.1, C3.1, C4.2, C5.2, C6.1, C7.1, C8.2, C9.2, C10.2, C11.2, C12.2 and 49 more in the pin evidence |
| 1 | PIXELOUT | R19.1 |
| 3 | V+ | C16.1, C19.1, GAIN0.3, IC2.5 (VCC), Q1.3 (D), R18.2, SERVO0.2, U4.7 (VDD), U4.8 (VDD) |
| 6 | VO+ | C22.1, FB1.2 (P$2) |
| 5 | VO- | C21.1, FB2.2 (P$2) |
