# BBB Breakout Cape · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U$1 · BeagleBone cape rows

P8 and P9 carry GPIO, AIN0 to AIN6, SCL, SDA and supply connections.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/beaglebone`

| Contact | Net | Other contacts on the net |
|---|---|---|
| P9.3 | 3.3V | C1.1, R1.2, R2.2, R3.2, SJ1.2, SJ5.2, U$4.23, U$5.23, U1.8 (VCC) |
| P9.4 | 3.3V | C1.1, R1.2, R2.2, R3.2, SJ1.2, SJ5.2, U$4.23, U$5.23, U1.8 (VCC) |
| P9.5 | 5V | U$4.22, U$5.22 |
| P9.6 | 5V | U$4.22, U$5.22 |
| P8.1 | GND | C1.2, D1.C, D2.C, R6.1, SJ3.1, SJ4.1, U$2.24, U$3.24, U$4.2, U$4.24, U$4.3, U$5.2 and 3 more in the pin evidence |
| P8.2 | GND | C1.2, D1.C, D2.C, R6.1, SJ3.1, SJ4.1, U$2.24, U$3.24, U$4.2, U$4.24, U$4.3, U$5.2 and 3 more in the pin evidence |
| P9.1 | GND | C1.2, D1.C, D2.C, R6.1, SJ3.1, SJ4.1, U$2.24, U$3.24, U$4.2, U$4.24, U$4.3, U$5.2 and 3 more in the pin evidence |
| P9.2 | GND | C1.2, D1.C, D2.C, R6.1, SJ3.1, SJ4.1, U$2.24, U$3.24, U$4.2, U$4.24, U$4.3, U$5.2 and 3 more in the pin evidence |
| P9.43 | GND | C1.2, D1.C, D2.C, R6.1, SJ3.1, SJ4.1, U$2.24, U$3.24, U$4.2, U$4.24, U$4.3, U$5.2 and 3 more in the pin evidence |
| P9.44 | GND | C1.2, D1.C, D2.C, R6.1, SJ3.1, SJ4.1, U$2.24, U$3.24, U$4.2, U$4.24, U$4.3, U$5.2 and 3 more in the pin evidence |
| P9.45 | GND | C1.2, D1.C, D2.C, R6.1, SJ3.1, SJ4.1, U$2.24, U$3.24, U$4.2, U$4.24, U$4.3, U$5.2 and 3 more in the pin evidence |
| P9.46 | GND | C1.2, D1.C, D2.C, R6.1, SJ3.1, SJ4.1, U$2.24, U$3.24, U$4.2, U$4.24, U$4.3, U$5.2 and 3 more in the pin evidence |
| P8.35 | Net-(U$1A-GPIO_8) | U$2.7 |
| P8.33 | Net-(U$1A-GPIO_9) | U$2.8 |
| P8.31 | Net-(U$1A-GPIO_10) | U$2.9 |
| P8.32 | Net-(U$1A-GPIO_11) | U$3.9 |
| P8.19 | Net-(U$1A-GPIO_22) | U$2.15 |
| P8.13 | Net-(U$1A-GPIO_23) | U$2.18 |
| P8.14 | Net-(U$1A-GPIO_26) | U$3.18 |
| P8.17 | Net-(U$1A-GPIO_27) | U$2.16 |
| P8.25 | Net-(U$1A-GPIO_32) | U$2.12 |
| P8.24 | Net-(U$1A-GPIO_33) | U$3.13 |
| P8.5 | Net-(U$1A-GPIO_34) | U$2.22 |
| P8.6 | Net-(U$1A-GPIO_35) | U$3.22 |
| P8.23 | Net-(U$1A-GPIO_36) | U$2.13 |
| P8.22 | Net-(U$1A-GPIO_37) | U$3.14 |
| P8.3 | Net-(U$1A-GPIO_38) | U$2.23 |
| P8.4 | Net-(U$1A-GPIO_39) | U$3.23 |
| P8.12 | Net-(U$1A-GPIO_44) | U$3.19 |
| P8.11 | Net-(U$1A-GPIO_45) | U$2.19 |
| P8.16 | Net-(U$1A-GPIO_46) | U$3.17 |
| P8.15 | Net-(U$1A-GPIO_47) | U$2.17 |
| P8.26 | Net-(U$1A-GPIO_61) | U$3.12 |
| P8.21 | Net-(U$1A-GPIO_62) | U$2.14 |
| P8.20 | Net-(U$1A-GPIO_63) | U$3.15 |
| P8.18 | Net-(U$1A-GPIO_65) | U$3.16 |
| P8.7 | Net-(U$1A-GPIO_66) | U$2.21 |
| P8.8 | Net-(U$1A-GPIO_67) | U$3.21 |
| P8.10 | Net-(U$1A-GPIO_68) | U$3.20 |
| P8.9 | Net-(U$1A-GPIO_69) | U$2.20 |
| P8.45 | Net-(U$1A-GPIO_70) | U$2.2 |
| P8.46 | Net-(U$1A-GPIO_71) | U$3.2 |
| P8.43 | Net-(U$1A-GPIO_72) | U$2.3 |
| P8.44 | Net-(U$1A-GPIO_73) | U$3.3 |
| P8.41 | Net-(U$1A-GPIO_74) | U$2.4 |
| P8.42 | Net-(U$1A-GPIO_75) | U$3.4 |
| P8.39 | Net-(U$1A-GPIO_76) | U$2.5 |
| P8.40 | Net-(U$1A-GPIO_77) | U$3.5 |
| P8.37 | Net-(U$1A-GPIO_78) | U$2.6 |
| P8.38 | Net-(U$1A-GPIO_79) | U$3.6 |
| P8.36 | Net-(U$1A-GPIO_80) | U$3.7 |
| P8.34 | Net-(U$1A-GPIO_81) | U$3.8 |
| P8.27 | Net-(U$1A-GPIO_86) | U$2.11 |
| P8.29 | Net-(U$1A-GPIO_87) | U$2.10 |
| P8.28 | Net-(U$1A-GPIO_88) | U$3.11 |
| P8.30 | Net-(U$1A-GPIO_89) | U$3.10 |
| P9.39 | Net-(U$1B-AIN0) | U$4.5 |
| P9.40 | Net-(U$1B-AIN1) | U$5.5 |
| P9.37 | Net-(U$1B-AIN2) | U$4.6 |
| P9.38 | Net-(U$1B-AIN3) | U$5.6 |
| P9.33 | Net-(U$1B-AIN4) | U$4.8 |
| P9.36 | Net-(U$1B-AIN5) | U$5.7 |
| P9.35 | Net-(U$1B-AIN6) | U$4.7 |
| P9.34 | Net-(U$1B-GNDA_ADC) | U$5.8 |
| P9.22 | Net-(U$1B-GPIO_2) | U$5.14 |
| P9.21 | Net-(U$1B-GPIO_3) | U$4.14 |
| P9.17 | Net-(U$1B-GPIO_4) | U$4.16 |
| P9.18 | Net-(U$1B-GPIO_5) | U$5.16 |
| P9.42 | Net-(U$1B-GPIO_7) | U$5.4 |
| P9.26 | Net-(U$1B-GPIO_14) | U$5.12 |
| P9.24 | Net-(U$1B-GPIO_15) | U$5.13 |
| P9.41 | Net-(U$1B-GPIO_20) | U$4.4 |
| P9.11 | Net-(U$1B-GPIO_30) | U$4.19 |
| P9.13 | Net-(U$1B-GPIO_31) | U$4.18 |
| P9.14 | Net-(U$1B-GPIO_40) | U$5.18 |
| P9.15 | Net-(U$1B-GPIO_48) | U$4.17 |
| P9.23 | Net-(U$1B-GPIO_49) | U$4.13 |
| P9.16 | Net-(U$1B-GPIO_51) | U$5.17 |
| P9.12 | Net-(U$1B-GPIO_60) | U$5.19 |
| P9.25 | Net-(U$1B-GPIO_117) | U$4.12 |
| P9.31 | Net-(U$1B-GPIO_120) | U$4.9 |
| P9.29 | Net-(U$1B-GPIO_121) | U$4.10 |
| P9.30 | Net-(U$1B-GPIO_122) | U$5.10 |
| P9.28 | Net-(U$1B-GPIO_123) | U$5.11 |
| P9.27 | Net-(U$1B-GPIO_125) | U$4.11 |
| P9.9 | Net-(U$1B-PWR_BUT) | U$4.20 |
| P9.7 | Net-(U$1B-SYS_5V-PadP9.7) | U$4.21 |
| P9.8 | Net-(U$1B-SYS_5V-PadP9.8) | U$5.21 |
| P9.10 | Net-(U$1B-SYS_RESET~{N}) | U$5.20 |
| P9.32 | Net-(U$1B-VDD_ADC) | U$5.9 |
| P9.19 | SCL | R5.1, U$4.15, U1.6 (SCL) |
| P9.20 | SDA | R4.1, U$5.15, U1.5 (SDA) |

## JP1 · Indicator contacts

JP1 reaches R7 and JP2 reaches R8 in the indicator branches.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(JP1-Pad1) | R7.1 |

## JP2 · Indicator contacts

JP1 reaches R7 and JP2 reaches R8 in the indicator branches.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(JP2-Pad1) | R8.1 |

## U$2 · Host breakout

BeagleBone cape contacts pass through to matching rows.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 24 | GND | C1.2, D1.C, D2.C, R6.1, SJ3.1, SJ4.1, U$1.P8.1 (DGND), U$1.P8.2 (DGND), U$1.P9.1 (DGND), U$1.P9.2 (DGND), U$1.P9.43 (DGND), U$1.P9.44 (DGND) and 10 more in the pin evidence |
| 7 | Net-(U$1A-GPIO_8) | U$1.P8.35 (GPIO_8) |
| 8 | Net-(U$1A-GPIO_9) | U$1.P8.33 (GPIO_9) |
| 9 | Net-(U$1A-GPIO_10) | U$1.P8.31 (GPIO_10) |
| 15 | Net-(U$1A-GPIO_22) | U$1.P8.19 (GPIO_22) |
| 18 | Net-(U$1A-GPIO_23) | U$1.P8.13 (GPIO_23) |
| 16 | Net-(U$1A-GPIO_27) | U$1.P8.17 (GPIO_27) |
| 12 | Net-(U$1A-GPIO_32) | U$1.P8.25 (GPIO_32) |
| 22 | Net-(U$1A-GPIO_34) | U$1.P8.5 (GPIO_34) |
| 13 | Net-(U$1A-GPIO_36) | U$1.P8.23 (GPIO_36) |
| 23 | Net-(U$1A-GPIO_38) | U$1.P8.3 (GPIO_38) |
| 19 | Net-(U$1A-GPIO_45) | U$1.P8.11 (GPIO_45) |
| 17 | Net-(U$1A-GPIO_47) | U$1.P8.15 (GPIO_47) |
| 14 | Net-(U$1A-GPIO_62) | U$1.P8.21 (GPIO_62) |
| 21 | Net-(U$1A-GPIO_66) | U$1.P8.7 (GPIO_66) |
| 20 | Net-(U$1A-GPIO_69) | U$1.P8.9 (GPIO_69) |
| 2 | Net-(U$1A-GPIO_70) | U$1.P8.45 (GPIO_70) |
| 3 | Net-(U$1A-GPIO_72) | U$1.P8.43 (GPIO_72) |
| 4 | Net-(U$1A-GPIO_74) | U$1.P8.41 (GPIO_74) |
| 5 | Net-(U$1A-GPIO_76) | U$1.P8.39 (GPIO_76) |
| 6 | Net-(U$1A-GPIO_78) | U$1.P8.37 (GPIO_78) |
| 11 | Net-(U$1A-GPIO_86) | U$1.P8.27 (GPIO_86) |
| 10 | Net-(U$1A-GPIO_87) | U$1.P8.29 (GPIO_87) |

## U$3 · Host breakout

BeagleBone cape contacts pass through to matching rows.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 24 | GND | C1.2, D1.C, D2.C, R6.1, SJ3.1, SJ4.1, U$1.P8.1 (DGND), U$1.P8.2 (DGND), U$1.P9.1 (DGND), U$1.P9.2 (DGND), U$1.P9.43 (DGND), U$1.P9.44 (DGND) and 10 more in the pin evidence |
| 9 | Net-(U$1A-GPIO_11) | U$1.P8.32 (GPIO_11) |
| 18 | Net-(U$1A-GPIO_26) | U$1.P8.14 (GPIO_26) |
| 13 | Net-(U$1A-GPIO_33) | U$1.P8.24 (GPIO_33) |
| 22 | Net-(U$1A-GPIO_35) | U$1.P8.6 (GPIO_35) |
| 14 | Net-(U$1A-GPIO_37) | U$1.P8.22 (GPIO_37) |
| 23 | Net-(U$1A-GPIO_39) | U$1.P8.4 (GPIO_39) |
| 19 | Net-(U$1A-GPIO_44) | U$1.P8.12 (GPIO_44) |
| 17 | Net-(U$1A-GPIO_46) | U$1.P8.16 (GPIO_46) |
| 12 | Net-(U$1A-GPIO_61) | U$1.P8.26 (GPIO_61) |
| 15 | Net-(U$1A-GPIO_63) | U$1.P8.20 (GPIO_63) |
| 16 | Net-(U$1A-GPIO_65) | U$1.P8.18 (GPIO_65) |
| 21 | Net-(U$1A-GPIO_67) | U$1.P8.8 (GPIO_67) |
| 20 | Net-(U$1A-GPIO_68) | U$1.P8.10 (GPIO_68) |
| 2 | Net-(U$1A-GPIO_71) | U$1.P8.46 (GPIO_71) |
| 3 | Net-(U$1A-GPIO_73) | U$1.P8.44 (GPIO_73) |
| 4 | Net-(U$1A-GPIO_75) | U$1.P8.42 (GPIO_75) |
| 5 | Net-(U$1A-GPIO_77) | U$1.P8.40 (GPIO_77) |
| 6 | Net-(U$1A-GPIO_79) | U$1.P8.38 (GPIO_79) |
| 7 | Net-(U$1A-GPIO_80) | U$1.P8.36 (GPIO_80) |
| 8 | Net-(U$1A-GPIO_81) | U$1.P8.34 (GPIO_81) |
| 11 | Net-(U$1A-GPIO_88) | U$1.P8.28 (GPIO_88) |
| 10 | Net-(U$1A-GPIO_89) | U$1.P8.30 (GPIO_89) |

## U$4 · Host breakout

Cape rows split SCL and SDA across the two headers with 3.3V and 5V supplies.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 23 | 3.3V | C1.1, R1.2, R2.2, R3.2, SJ1.2, SJ5.2, U$1.P9.3 (VDD_3V3), U$1.P9.4 (VDD_3V3), U$5.23, U1.8 (VCC) |
| 22 | 5V | U$1.P9.5 (VDD_5V), U$1.P9.6 (VDD_5V), U$5.22 |
| 2 | GND | C1.2, D1.C, D2.C, R6.1, SJ3.1, SJ4.1, U$1.P8.1 (DGND), U$1.P8.2 (DGND), U$1.P9.1 (DGND), U$1.P9.2 (DGND), U$1.P9.43 (DGND), U$1.P9.44 (DGND) and 8 more in the pin evidence |
| 24 | GND | C1.2, D1.C, D2.C, R6.1, SJ3.1, SJ4.1, U$1.P8.1 (DGND), U$1.P8.2 (DGND), U$1.P9.1 (DGND), U$1.P9.2 (DGND), U$1.P9.43 (DGND), U$1.P9.44 (DGND) and 8 more in the pin evidence |
| 3 | GND | C1.2, D1.C, D2.C, R6.1, SJ3.1, SJ4.1, U$1.P8.1 (DGND), U$1.P8.2 (DGND), U$1.P9.1 (DGND), U$1.P9.2 (DGND), U$1.P9.43 (DGND), U$1.P9.44 (DGND) and 8 more in the pin evidence |
| 5 | Net-(U$1B-AIN0) | U$1.P9.39 (AIN0) |
| 6 | Net-(U$1B-AIN2) | U$1.P9.37 (AIN2) |
| 8 | Net-(U$1B-AIN4) | U$1.P9.33 (AIN4) |
| 7 | Net-(U$1B-AIN6) | U$1.P9.35 (AIN6) |
| 14 | Net-(U$1B-GPIO_3) | U$1.P9.21 (GPIO_3) |
| 16 | Net-(U$1B-GPIO_4) | U$1.P9.17 (GPIO_4) |
| 4 | Net-(U$1B-GPIO_20) | U$1.P9.41 (GPIO_20) |
| 19 | Net-(U$1B-GPIO_30) | U$1.P9.11 (GPIO_30) |
| 18 | Net-(U$1B-GPIO_31) | U$1.P9.13 (GPIO_31) |
| 17 | Net-(U$1B-GPIO_48) | U$1.P9.15 (GPIO_48) |
| 13 | Net-(U$1B-GPIO_49) | U$1.P9.23 (GPIO_49) |
| 12 | Net-(U$1B-GPIO_117) | U$1.P9.25 (GPIO_117) |
| 9 | Net-(U$1B-GPIO_120) | U$1.P9.31 (GPIO_120) |
| 10 | Net-(U$1B-GPIO_121) | U$1.P9.29 (GPIO_121) |
| 11 | Net-(U$1B-GPIO_125) | U$1.P9.27 (GPIO_125) |
| 20 | Net-(U$1B-PWR_BUT) | U$1.P9.9 (PWR_BUT) |
| 21 | Net-(U$1B-SYS_5V-PadP9.7) | U$1.P9.7 (SYS_5V) |
| 15 | SCL | R5.1, U$1.P9.19 (I2C2_SCL), U1.6 (SCL) |

## U$5 · Host breakout

Cape rows split SCL and SDA across the two headers with 3.3V and 5V supplies.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 23 | 3.3V | C1.1, R1.2, R2.2, R3.2, SJ1.2, SJ5.2, U$1.P9.3 (VDD_3V3), U$1.P9.4 (VDD_3V3), U$4.23, U1.8 (VCC) |
| 22 | 5V | U$1.P9.5 (VDD_5V), U$1.P9.6 (VDD_5V), U$4.22 |
| 2 | GND | C1.2, D1.C, D2.C, R6.1, SJ3.1, SJ4.1, U$1.P8.1 (DGND), U$1.P8.2 (DGND), U$1.P9.1 (DGND), U$1.P9.2 (DGND), U$1.P9.43 (DGND), U$1.P9.44 (DGND) and 8 more in the pin evidence |
| 24 | GND | C1.2, D1.C, D2.C, R6.1, SJ3.1, SJ4.1, U$1.P8.1 (DGND), U$1.P8.2 (DGND), U$1.P9.1 (DGND), U$1.P9.2 (DGND), U$1.P9.43 (DGND), U$1.P9.44 (DGND) and 8 more in the pin evidence |
| 3 | GND | C1.2, D1.C, D2.C, R6.1, SJ3.1, SJ4.1, U$1.P8.1 (DGND), U$1.P8.2 (DGND), U$1.P9.1 (DGND), U$1.P9.2 (DGND), U$1.P9.43 (DGND), U$1.P9.44 (DGND) and 8 more in the pin evidence |
| 5 | Net-(U$1B-AIN1) | U$1.P9.40 (AIN1) |
| 6 | Net-(U$1B-AIN3) | U$1.P9.38 (AIN3) |
| 7 | Net-(U$1B-AIN5) | U$1.P9.36 (AIN5) |
| 8 | Net-(U$1B-GNDA_ADC) | U$1.P9.34 (GNDA_ADC) |
| 14 | Net-(U$1B-GPIO_2) | U$1.P9.22 (GPIO_2) |
| 16 | Net-(U$1B-GPIO_5) | U$1.P9.18 (GPIO_5) |
| 4 | Net-(U$1B-GPIO_7) | U$1.P9.42 (GPIO_7) |
| 12 | Net-(U$1B-GPIO_14) | U$1.P9.26 (GPIO_14) |
| 13 | Net-(U$1B-GPIO_15) | U$1.P9.24 (GPIO_15) |
| 18 | Net-(U$1B-GPIO_40) | U$1.P9.14 (GPIO_40) |
| 17 | Net-(U$1B-GPIO_51) | U$1.P9.16 (GPIO_51) |
| 19 | Net-(U$1B-GPIO_60) | U$1.P9.12 (GPIO_60) |
| 10 | Net-(U$1B-GPIO_122) | U$1.P9.30 (GPIO_122) |
| 11 | Net-(U$1B-GPIO_123) | U$1.P9.28 (GPIO_123) |
| 21 | Net-(U$1B-SYS_5V-PadP9.8) | U$1.P9.8 (SYS_5V) |
| 20 | Net-(U$1B-SYS_RESET~{N}) | U$1.P9.10 (SYS_RESET~{N}) |
| 9 | Net-(U$1B-VDD_ADC) | U$1.P9.32 (VDD_ADC) |
| 15 | SDA | R4.1, U$1.P9.20 (I2C2_SDA), U1.5 (SDA) |
