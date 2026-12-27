# Spark Fun Qwiic Micro SAMD21 E · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J1 QWIIC_RIGHT_ANGLE / U3 ATSAMD21E18A-U

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C2.1, C3.1, J1.2, JP1.2, R2.2, R4.2, U1.5 (OUT), U2.3 (~{WP}(D2)), U2.7 (~{HOLD}(D3)), U2.8 (VCC), U3.VDD (VDDANA) and 1 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C3.2, C4.1, D2.C, D3.C, J1.1, J4.2, J5.GND, J5.SHIELD, J5.SHIELD10 (SHIELD), J5.SHIELD2 (SHIELD) and 16 more in the pin evidence |
| 4 | SCL | J1.4, U3.PA09 (D8_PA09/INT9/0:1/2:1/I2S) |
| 3 | SDA | J1.3, U3.PA08 (D0_PA08/NMI/0:0/2:0/I2S) |

## J3 · SPI access

Access the synchronous serial bus · Exposes D5, D6, D7, DAC, MISO, MOSI, SCK · connects to U3 ATSAMD21E18A-U

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D5 | U3.PA00 (D5_PA00/INT0/1:0/XIN32) |
| 2 | D6 | U3.PA01 (D6_PA01/INT1/1:1/XOUT32) |
| 1 | D7 | U3.PA04 (D7_PA04/INT4/VREFB/0:0) |
| 7 | DAC | U3.PA02 (D1_PA02/INT2/DAC) |
| 5 | MISO | U3.PA05 (D3_PA05/INT5/0:1) |
| 6 | MOSI | U3.PA06 (D2_PA06/INT5/0:2) |
| 4 | SCK | U3.PA07 (D4_PA07/INT7/0:3/I2S) |

## J7 · UART serial

Connect serial transmit and receive lines · Exposes RX, TX · connects to U3 ATSAMD21E18A-U

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | RX | U3.PA23 (PA23/INT7/3:1_D16) |
| 1 | TX | U3.PA22 (PA22/INT6/3:0_D17) |
