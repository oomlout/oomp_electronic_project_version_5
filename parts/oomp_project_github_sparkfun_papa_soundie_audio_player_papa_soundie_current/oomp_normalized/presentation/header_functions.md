# Papa Soundie · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J12 · AVR reset

Single RST pin reaches U1 and S1.

[Highlight B42](functional_blocks.html#B42) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | RST | C8.2, R9.1, S1.3 (2), U1.29 (PC6(/RESET)) |

## J10 · Decoder USB

USBN and USBP route directly to VS1000D U2 without power pins.

[Highlight B43](functional_blocks.html#B43) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | USBN | U2.36 (USBN) |
| 1 | USBP | U2.35 (USBP) |

## J11 · Decoder UART

VS_RX and VS_TX access U2 separately from U1 serial.

[Highlight B44](functional_blocks.html#B44) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | VS_RX | R16.1, U2.27 (RX/GPIO1_4) |
| 1 | VS_TX | U2.26 (TX/GPIO1_5) |

## J3 · Stereo output

L_AC and R_AC share J1 after R6/C9 and R7/C10 from U2. The source describes amplified loads.

[Highlight B45](functional_blocks.html#B45) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | L_AC | C9.2, J1.TIP (LEFT), R5.2 |
| 1 | R_AC | C10.2, J1.RING (RIGHT), R4.2 |

## J5 · Regulated rail

U3 VCC and ground supply U1 and the card.

[Highlight B46](functional_blocks.html#B46) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.1, C2.1, C4.2, C5.2, C6.2, C7.2, C11.2, C12.2, C13.2, C15.2, J1.SLEEVE, J2.GND and 36 more in the pin evidence |
| 2 | VCC | J2.VCC, R2.1, R3.1, U2.17 (NFALE/GPIO0_13), U4.3 (~{WP(D2})), U4.7 (~{HOLD(D3})), U4.8 (VCC), C14.1, J7.3, R9.2, U1.18 (AVCC), U1.4 (VCC) and 2 more in the pin evidence |

## J8 · ADC breakout

Access A0 and A1 on U1.

[Highlight B47](functional_blocks.html#B47) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | U1.23 (PC0(ADC0)) |
| 2 | A1 | U1.24 (PC1(ADC1)) |

## J9 · RAW supply

RAW feeds U3 and U2 with ground return.

[Highlight B48](functional_blocks.html#B48) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.1, C2.1, C4.2, C5.2, C6.2, C7.2, C11.2, C12.2, C13.2, C15.2, J1.SLEEVE, J2.GND and 36 more in the pin evidence |
| 2 | RAW | U2.33 (VHIGH), C3.1, J4.P$4 (VCC), U3.1 (IN), U3.3 (EN) |

## J7 · I2C breakout

SDA/SCL labelled on U1 PC4/5 with VCC and ground. No onboard I2C peripheral.

[Highlight B49](functional_blocks.html#B49) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.1, C2.1, C4.2, C5.2, C6.2, C7.2, C11.2, C12.2, C13.2, C15.2, J1.SLEEVE, J2.GND and 36 more in the pin evidence |
| 1 | SCL | U1.28 (PC5(ADC5/SCL)) |
| 2 | SDA | U1.27 (PC4(ADC4/SDA)) |
| 3 | VCC | J2.VCC, R2.1, R3.1, U2.17 (NFALE/GPIO0_13), U4.3 (~{WP(D2})), U4.7 (~{HOLD(D3})), U4.8 (VCC), C14.1, J5.2, R9.2, U1.18 (AVCC), U1.4 (VCC) and 2 more in the pin evidence |

## J6 · Controller SPI

Expose U1 MOSI, MISO, SCK, D9 and D10 separately from U2 storage buses.

[Highlight B50](functional_blocks.html#B50) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | D9 | U1.13 (PB1(OC1A)) |
| 4 | D10 | U1.14 (PB2(SS/OC1B)) |
| 2 | MISO | U1.16 (PB4(MISO)) |
| 3 | MOSI | U1.15 (PB3(MOSI/OC2)) |
| 1 | SCK | R17.2, U1.17 (PB5(SCK)) |

## J4 · Serial programming

RXI/TXO reach U1. DTR reaches RST via C8. RAW supplies U3 and U2.

[Highlight B51](functional_blocks.html#B51) · Physical role `connector/header/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| P$1 | DTR | C8.1 |
| P$5 | GND | C1.1, C2.1, C4.2, C5.2, C6.2, C7.2, C11.2, C12.2, C13.2, C15.2, J1.SLEEVE, J2.GND and 35 more in the pin evidence |
| P$6 | GND | C1.1, C2.1, C4.2, C5.2, C6.2, C7.2, C11.2, C12.2, C13.2, C15.2, J1.SLEEVE, J2.GND and 35 more in the pin evidence |
| P$4 | RAW | U2.33 (VHIGH), C3.1, J9.2, U3.1 (IN), U3.3 (EN) |
| P$3 | RXI | U1.30 (PD0(RXD)) |
| P$2 | TXO | U1.31 (PD1(TXD)) |
