# cryptocape · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP14 · RTC outputs

RTC1 provides 32KHZ and SQW contacts.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 32KHZ | RTC1.1 (32KHZ) |
| 2 | SQW | RTC1.3 (SQW) |

## JP13 · Write protect

A shunt can ground the U3 write protect pin. Check fitted state.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | AES1.4 (GND), BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2 and 38 more in the pin evidence |
| 1 | Net-(U3-WP) | R12.1, U3.7 (WP) |

## JP7 · I2C2 access

I2C2_SCL to AES1. I2C2_SDA to AES1.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | I2C2_SCL | AES1.6 (SCL), ECC1.6 (SCL), R11.1, RTC1.8 (SCL), SHA1.6 (SCL), TPM1.2 (SCL), U$2.P9.19 (I2C2_SCL), U2.28 (PC5(ADC5/SCL)), U3.6 (SCL) |
| 2 | I2C2_SDA | AES1.5 (SDA), ECC1.5 (SDA), R10.1, RTC1.7 (SDA), SHA1.5 (SDA), TPM1.1 (SDA), U$2.P9.20 (I2C2_SDA), U2.27 (PC4(ADC4/SDA)), U3.5 (SDA) |

## JP8 · Host serial

D0 and D1 reach the host. Check both JP3 and JP4 before expecting a UART connection through to U2.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D0 | JP3.2, U$2.P9.13 (GPIO_31) |
| 2 | D1 | JP4.2, U$2.P9.11 (GPIO_30) |

## JP6 · Analog access

A0 to U2. A1 to U2. A2 to U2. A3 to U2.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | A0 | U2.23 (PC0(ADC0)) |
| 3 | A1 | U2.24 (PC1(ADC1)) |
| 2 | A2 | U2.25 (PC2(ADC2)) |
| 1 | A3 | U2.26 (PC3(ADC3)) |

## JP5 · GPIO access

D2 to D10 connect to U2 alongside 3.3V and GND.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | AES1.8 (VCC), C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, C11.1 and 27 more in the pin evidence |
| 3 | D2 | U2.32 (PD2(INT0)) |
| 4 | D3 | U2.1 (PD3(INT1)) |
| 5 | D4 | U2.2 (PD4(XCK/T0)) |
| 6 | D5 | U2.9 (PD5(T1)) |
| 7 | D6 | U2.10 (PD6(AIN0)) |
| 8 | D7 | U2.11 (PD7(AIN1)) |
| 9 | D8 | U2.12 (PB0(ICP)) |
| 10 | D9 | U2.13 (PB1(OC1A)) |
| 11 | D10 | U2.14 (PB2(SS/OC1B)) |
| 1 | GND | AES1.4 (GND), BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2 and 38 more in the pin evidence |

## JP3 · UART links

One data line per shunt. D0 and D1 are separate from the primed U2 nets unless linked.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | D0 | JP8.1, U$2.P9.13 (GPIO_31) |
| 1 | D0' | U2.30 (PD0(RXD)) |

## JP4 · UART links

One data line per shunt. D0 and D1 are separate from the primed U2 nets unless linked.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | D1 | JP8.2, U$2.P9.11 (GPIO_30) |
| 1 | D1' | U2.31 (PD1(TXD)) |

## U$2 · BeagleBone cape

I2C2_SCL and I2C2_SDA reach RTC1. D0 and D1 depend on JP3 and JP4 links to U2. Check SYS_RESET.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header/beaglebone`

| Contact | Net | Other contacts on the net |
|---|---|---|
| P9.3 | 3.3V | AES1.8 (VCC), C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, C11.1 and 26 more in the pin evidence |
| P9.4 | 3.3V | AES1.8 (VCC), C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, C11.1 and 26 more in the pin evidence |
| P9.23 | AT328P_RST | J1.5, R1.1, U2.29 (PC6(/RESET)) |
| P8.11 | AUTH0 | AES1.2 (AUTHO) |
| P9.13 | D0 | JP3.2, JP8.1 |
| P9.11 | D1 | JP4.2, JP8.2 |
| P8.1 | GND | AES1.4 (GND), BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2 and 31 more in the pin evidence |
| P8.2 | GND | AES1.4 (GND), BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2 and 31 more in the pin evidence |
| P9.1 | GND | AES1.4 (GND), BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2 and 31 more in the pin evidence |
| P9.2 | GND | AES1.4 (GND), BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2 and 31 more in the pin evidence |
| P9.43 | GND | AES1.4 (GND), BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2 and 31 more in the pin evidence |
| P9.44 | GND | AES1.4 (GND), BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2 and 31 more in the pin evidence |
| P9.45 | GND | AES1.4 (GND), BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2 and 31 more in the pin evidence |
| P9.46 | GND | AES1.4 (GND), BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2 and 31 more in the pin evidence |
| P9.19 | I2C2_SCL | AES1.6 (SCL), ECC1.6 (SCL), JP7.1, R11.1, RTC1.8 (SCL), SHA1.6 (SCL), TPM1.2 (SCL), U2.28 (PC5(ADC5/SCL)), U3.6 (SCL) |
| P9.20 | I2C2_SDA | AES1.5 (SDA), ECC1.5 (SDA), JP7.2, R10.1, RTC1.7 (SDA), SHA1.5 (SDA), TPM1.1 (SDA), U2.27 (PC4(ADC4/SDA)), U3.5 (SDA) |
| P9.10 | SYS_RESET | TPM1.16 (RST) |
| P8.35 | unconnected-(U$2A-GPIO_8-PadP8.35) | — |
| P8.33 | unconnected-(U$2A-GPIO_9-PadP8.33) | — |
| P8.31 | unconnected-(U$2A-GPIO_10-PadP8.31) | — |
| P8.32 | unconnected-(U$2A-GPIO_11-PadP8.32) | — |
| P8.19 | unconnected-(U$2A-GPIO_22-PadP8.19) | — |
| P8.13 | unconnected-(U$2A-GPIO_23-PadP8.13) | — |
| P8.14 | unconnected-(U$2A-GPIO_26-PadP8.14) | — |
| P8.17 | unconnected-(U$2A-GPIO_27-PadP8.17) | — |
| P8.25 | unconnected-(U$2A-GPIO_32-PadP8.25) | — |
| P8.24 | unconnected-(U$2A-GPIO_33-PadP8.24) | — |
| P8.5 | unconnected-(U$2A-GPIO_34-PadP8.5) | — |
| P8.6 | unconnected-(U$2A-GPIO_35-PadP8.6) | — |
| P8.23 | unconnected-(U$2A-GPIO_36-PadP8.23) | — |
| P8.22 | unconnected-(U$2A-GPIO_37-PadP8.22) | — |
| P8.3 | unconnected-(U$2A-GPIO_38-PadP8.3) | — |
| P8.4 | unconnected-(U$2A-GPIO_39-PadP8.4) | — |
| P8.12 | unconnected-(U$2A-GPIO_44-PadP8.12) | — |
| P8.16 | unconnected-(U$2A-GPIO_46-PadP8.16) | — |
| P8.15 | unconnected-(U$2A-GPIO_47-PadP8.15) | — |
| P8.26 | unconnected-(U$2A-GPIO_61-PadP8.26) | — |
| P8.21 | unconnected-(U$2A-GPIO_62-PadP8.21) | — |
| P8.20 | unconnected-(U$2A-GPIO_63-PadP8.20) | — |
| P8.18 | unconnected-(U$2A-GPIO_65-PadP8.18) | — |
| P8.7 | unconnected-(U$2A-GPIO_66-PadP8.7) | — |
| P8.8 | unconnected-(U$2A-GPIO_67-PadP8.8) | — |
| P8.10 | unconnected-(U$2A-GPIO_68-PadP8.10) | — |
| P8.9 | unconnected-(U$2A-GPIO_69-PadP8.9) | — |
| P8.45 | unconnected-(U$2A-GPIO_70-PadP8.45) | — |
| P8.46 | unconnected-(U$2A-GPIO_71-PadP8.46) | — |
| P8.43 | unconnected-(U$2A-GPIO_72-PadP8.43) | — |
| P8.44 | unconnected-(U$2A-GPIO_73-PadP8.44) | — |
| P8.41 | unconnected-(U$2A-GPIO_74-PadP8.41) | — |
| P8.42 | unconnected-(U$2A-GPIO_75-PadP8.42) | — |
| P8.39 | unconnected-(U$2A-GPIO_76-PadP8.39) | — |
| P8.40 | unconnected-(U$2A-GPIO_77-PadP8.40) | — |
| P8.37 | unconnected-(U$2A-GPIO_78-PadP8.37) | — |
| P8.38 | unconnected-(U$2A-GPIO_79-PadP8.38) | — |
| P8.36 | unconnected-(U$2A-GPIO_80-PadP8.36) | — |
| P8.34 | unconnected-(U$2A-GPIO_81-PadP8.34) | — |
| P8.27 | unconnected-(U$2A-GPIO_86-PadP8.27) | — |
| P8.29 | unconnected-(U$2A-GPIO_87-PadP8.29) | — |
| P8.28 | unconnected-(U$2A-GPIO_88-PadP8.28) | — |
| P8.30 | unconnected-(U$2A-GPIO_89-PadP8.30) | — |
| P9.39 | unconnected-(U$2B-AIN0-PadP9.39) | — |
| P9.40 | unconnected-(U$2B-AIN1-PadP9.40) | — |
| P9.37 | unconnected-(U$2B-AIN2-PadP9.37) | — |
| P9.38 | unconnected-(U$2B-AIN3-PadP9.38) | — |
| P9.33 | unconnected-(U$2B-AIN4-PadP9.33) | — |
| P9.36 | unconnected-(U$2B-AIN5-PadP9.36) | — |
| P9.35 | unconnected-(U$2B-AIN6-PadP9.35) | — |
| P9.34 | unconnected-(U$2B-GNDA_ADC-PadP9.34) | — |
| P9.22 | unconnected-(U$2B-GPIO_2-PadP9.22) | — |
| P9.21 | unconnected-(U$2B-GPIO_3-PadP9.21) | — |
| P9.17 | unconnected-(U$2B-GPIO_4-PadP9.17) | — |
| P9.18 | unconnected-(U$2B-GPIO_5-PadP9.18) | — |
| P9.42 | unconnected-(U$2B-GPIO_7-PadP9.42) | — |
| P9.26 | unconnected-(U$2B-GPIO_14-PadP9.26) | — |
| P9.24 | unconnected-(U$2B-GPIO_15-PadP9.24) | — |
| P9.41 | unconnected-(U$2B-GPIO_20-PadP9.41) | — |
| P9.14 | unconnected-(U$2B-GPIO_40-PadP9.14) | — |
| P9.15 | unconnected-(U$2B-GPIO_48-PadP9.15) | — |
| P9.16 | unconnected-(U$2B-GPIO_51-PadP9.16) | — |
| P9.12 | unconnected-(U$2B-GPIO_60-PadP9.12) | — |
| P9.25 | unconnected-(U$2B-GPIO_117-PadP9.25) | — |
| P9.31 | unconnected-(U$2B-GPIO_120-PadP9.31) | — |
| P9.29 | unconnected-(U$2B-GPIO_121-PadP9.29) | — |
| P9.30 | unconnected-(U$2B-GPIO_122-PadP9.30) | — |
| P9.28 | unconnected-(U$2B-GPIO_123-PadP9.28) | — |
| P9.27 | unconnected-(U$2B-GPIO_125-PadP9.27) | — |
| P9.9 | unconnected-(U$2B-PWR_BUT-PadP9.9) | — |
| P9.7 | unconnected-(U$2B-SYS_5V-PadP9.7) | — |
| P9.8 | unconnected-(U$2B-SYS_5V-PadP9.8) | — |
| P9.5 | unconnected-(U$2B-VDD_5V-PadP9.5) | — |
| P9.6 | unconnected-(U$2B-VDD_5V-PadP9.6) | — |
| P9.32 | unconnected-(U$2B-VDD_ADC-PadP9.32) | — |

## J1 · AVR programming

MISO, MOSI, SCK and AT328P_RST go to U2. Verify target 3.3V and GND.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header/isp`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | AES1.8 (VCC), C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, C10.1, C11.1 and 27 more in the pin evidence |
| 5 | AT328P_RST | R1.1, U$2.P9.23 (GPIO_49), U2.29 (PC6(/RESET)) |
| 6 | GND | AES1.4 (GND), BAT1.GND (-), C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2 and 38 more in the pin evidence |
| 1 | MISO | U2.16 (PB4(MISO)) |
| 4 | MOSI | U2.15 (PB3(MOSI/OC2)) |
| 3 | SCK | R2.2, U2.17 (PB5(SCK)) |
