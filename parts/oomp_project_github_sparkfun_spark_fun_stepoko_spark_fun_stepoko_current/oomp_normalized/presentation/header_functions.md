# Spark Fun Stepoko · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP19 · Motion outputs

D2 to D4 set steps and D5 to D7 direction for the three drivers. Check STEP_ENABLE and separate VIN and 5V.

[Highlight B107](functional_blocks.html#B107) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 5V | C3.1, C5.1, C39.1, C40.+, C50.2, D16.C, J1.2, JP2.2, L1.P$2 (2), R6.2, R9.2, R18.2 and 36 more in the pin evidence |
| 7 | D2-STEP-X | R39.2, U1.32 (PD2(INT0)), U5.19 (STEP) |
| 8 | D3-STEP-Y | R43.2, U1.1 (PD3(INT1)), U8.19 (STEP) |
| 9 | D4-STEP-Z | R47.2, U1.2 (PD4(XCK/T0)), U9.19 (STEP) |
| 12 | D5-DIR-X | R32.2, U1.9 (PD5(T1)), U5.3 (DIR) |
| 11 | D6-DIR-Y | R42.2, U1.10 (PD6(AIN0)), U8.3 (DIR) |
| 10 | D7-DIR-Z | R46.2, U1.11 (PD7(AIN1)), U9.3 (DIR) |
| 1 | GND | C3.2, C4.2, C5.2, C9.2, C39.2, C40.-, C41.-, C42.2, C47.2, C50.1, C51.1, C53.2 and 174 more in the pin evidence |
| 2 | GND | C3.2, C4.2, C5.2, C9.2, C39.2, C40.-, C41.-, C42.2, C47.2, C50.1, C51.1, C53.2 and 174 more in the pin evidence |
| 6 | STEP_ENABLE | U3.2 (A), U7.4 (Y), U5.26 (ENABLEN), U8.26 (ENABLEN), U9.26 (ENABLEN) |
| 4 | VIN | C2.2, C4.1, C41.+, JP2.1, JP2.3, JP6.PWR, R50.1, R51.1, R55.2, R56.1, U4.1 (VIN), U10.1 (IN) and 19 more in the pin evidence |
| 5 | VIN | C2.2, C4.1, C41.+, JP2.1, JP2.3, JP6.PWR, R50.1, R51.1, R55.2, R56.1, U4.1 (VIN), U10.1 (IN) and 19 more in the pin evidence |

## JP2 · CNC controls

RXI and TXO share serial with U2. A0 to A5 include hold, restart and probe. Spindle lines share J1. Check ESTOP and supply rails.

[Highlight B108](functional_blocks.html#B108) · Physical role `connector/header/control`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | C3.1, C5.1, C39.1, C40.+, C50.2, D16.C, J1.2, JP19.3, L1.P$2 (2), R6.2, R9.2, R18.2 and 36 more in the pin evidence |
| 6 | A0-RESET/ABORT | U1.23 (PC0(ADC0)) |
| 8 | A1-FEED_HOLD | U1.24 (PC1(ADC1)) |
| 10 | A2-CYCLE_START/RESUME | U1.25 (PC2(ADC2)) |
| 12 | A3-COOLANT_ENABLE | U1.26 (PC3(ADC3)) |
| 14 | A4 | U1.27 (PC4(ADC4/SDA)) |
| 16 | A5-PROBE | U1.28 (PC5(ADC5/SCL)), U6.8 (4Y) |
| 24 | A6 | U1.19 (ADC6) |
| 23 | A7 | U1.22 (ADC7) |
| 19 | AREF | C51.2, U1.20 (AREF) |
| 4 | ESTOP-LOGIC | R40.2, U6.10 (5Y), U7.2 (B) |
| 11 | GND | C3.2, C4.2, C5.2, C9.2, C39.2, C40.-, C41.-, C42.2, C47.2, C50.1, C51.1, C53.2 and 170 more in the pin evidence |
| 13 | GND | C3.2, C4.2, C5.2, C9.2, C39.2, C40.-, C41.-, C42.2, C47.2, C50.1, C51.1, C53.2 and 170 more in the pin evidence |
| 15 | GND | C3.2, C4.2, C5.2, C9.2, C39.2, C40.-, C41.-, C42.2, C47.2, C50.1, C51.1, C53.2 and 170 more in the pin evidence |
| 17 | GND | C3.2, C4.2, C5.2, C9.2, C39.2, C40.-, C41.-, C42.2, C47.2, C50.1, C51.1, C53.2 and 170 more in the pin evidence |
| 20 | GND | C3.2, C4.2, C5.2, C9.2, C39.2, C40.-, C41.-, C42.2, C47.2, C50.1, C51.1, C53.2 and 170 more in the pin evidence |
| 9 | GND | C3.2, C4.2, C5.2, C9.2, C39.2, C40.-, C41.-, C42.2, C47.2, C50.1, C51.1, C53.2 and 170 more in the pin evidence |
| 26 | MOSI-D11-SPINDLE_PWM | J1.4, U1.15 (PB3(MOSI/OC2)) |
| 18 | RESET | C52.1, J1.5, R6.1, S4.3 (2), U1.29 (PC6(/RESET)) |
| 21 | RXI | R58.1, U1.30 (PD0(RXD)) |
| 25 | SCK-D13-SPINDLE_DIR | J1.3, U1.17 (PB5(SCK)) |
| 22 | TXO | R57.1, U1.31 (PD1(TXD)) |
| 5 | VCC | C42.1, JP15.2, U10.2 (OUT) |
| 7 | VCC | C42.1, JP15.2, U10.2 (OUT) |
| 1 | VIN | C2.2, C4.1, C41.+, JP6.PWR, JP19.4, JP19.5, R50.1, R51.1, R55.2, R56.1, U4.1 (VIN), U10.1 (IN) and 19 more in the pin evidence |
| 3 | VIN | C2.2, C4.1, C41.+, JP6.PWR, JP19.4, JP19.5, R50.1, R51.1, R55.2, R56.1, U4.1 (VIN), U10.1 (IN) and 19 more in the pin evidence |

## J1 · AVR programming

MISO on D12 doubles as the Z limit. D11 MOSI and D13 SCK also control the spindle. Check RESET.

[Highlight B109](functional_blocks.html#B109) · Physical role `connector/header/isp`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | C3.1, C5.1, C39.1, C40.+, C50.2, D16.C, JP2.2, JP19.3, L1.P$2 (2), R6.2, R9.2, R18.2 and 36 more in the pin evidence |
| 6 | GND | C3.2, C4.2, C5.2, C9.2, C39.2, C40.-, C41.-, C42.2, C47.2, C50.1, C51.1, C53.2 and 175 more in the pin evidence |
| 1 | MISO-D12-LIMIT-Z | R45.2, U1.16 (PB4(MISO)), U6.6 (3Y) |
| 4 | MOSI-D11-SPINDLE_PWM | JP2.26, U1.15 (PB3(MOSI/OC2)) |
| 5 | RESET | C52.1, JP2.18, R6.1, S4.3 (2), U1.29 (PC6(/RESET)) |
| 3 | SCK-D13-SPINDLE_DIR | JP2.25, U1.17 (PB5(SCK)) |
