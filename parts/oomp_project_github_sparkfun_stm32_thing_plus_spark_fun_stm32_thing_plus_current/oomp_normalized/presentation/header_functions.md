# Spark Fun STM32 Thing Plus · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · Thing Plus power

SCL and SDA share J3. EN reaches U2. V_USB and V_BATT are distinct.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D5 | U4.38 (PC7) |
| 4 | D6 | U4.37 (PC6/I2S2_MCK) |
| 5 | D9 | U4.61 (PB8) |
| 6 | D10 | U4.62 (PB9) |
| 7 | D11 | U4.11 (PC3) |
| 8 | D12 | U4.10 (PC2) |
| 9 | D13 | R12.2, U4.9 (PC1) |
| 11 | EN | R3.1, U2.3 (EN) |
| 2 | SCL | J3.4, U4.58 (PB6) |
| 1 | SDA | J3.3, U4.59 (PB7) |
| 12 | V_BATT | C4.1, D1.A, J2.2 (+), U1.3 (VBAT) |
| 10 | V_USB | C3.1, D2.A, D4.A, J1.VBUS1 (VBUS), J1.VBUS2 (VBUS), U1.4 (VIN) |

## J5 · Thing Plus I/O

D0/RX and D1/TX join U4. CIPO, COPI and SCK are separate from FLASH. Check BOOT0 and reset.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 3.3V | C2.1, C8.1, C9.1, C10.1, C11.1, C12.1, C13.1, C14.1, C20.1, J3.2, J6.1 (VCC), J7.VCC and 16 more in the pin evidence |
| 12 | A0 | U4.20 (PA4/SPI1_NSS) |
| 11 | A1 | U4.21 (PA5/SPI1_SCK) |
| 10 | A2 | U4.22 (PA6/SPI1_MISO) |
| 9 | A3 | U4.23 (PA7/SPI1_MOSI) |
| 8 | A4 | U4.24 (PC4) |
| 7 | A5 | U4.25 (PC5) |
| 1 | BOOT0 | R7.2, S1.1, S1.2 (1), U4.60 (BOOT0) |
| 4 | CIPO | U4.35 (PB14/I2S2_XD) |
| 5 | COPI | U4.36 (PB15/I2S2_SD) |
| 3 | D0/RX | U4.30 (PB11) |
| 2 | D1/TX | U4.29 (PB10) |
| 13 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2 and 37 more in the pin evidence |
| 6 | SCK | U4.34 (PB13/I2S2_CK) |
| 14 | unconnected-(J5-Pad14) | — |
| 16 | ~{RESET} | C15.1, J6.10 (~{RESET}), R8.1, S2.1, S2.2 (1), U4.7 (NRST) |

## J6 · SWD debug

SWDIO and SWCLK reach the controller. Check reset and target supply before attaching a probe.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, C8.1, C9.1, C10.1, C11.1, C12.1, C13.1, C14.1, C20.1, J3.2, J5.15, J7.VCC and 16 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2 and 35 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2 and 35 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C8.2, C9.2, C10.2, C11.2, C12.2, C13.2 and 35 more in the pin evidence |
| 4 | SWCLK | TP2.P$1 (1), U4.49 (PA14/JTCK) |
| 2 | SWDIO | TP1.P$1 (1), U4.46 (PA13/JTMS) |
| 6 | unconnected-(J6-SWO-Pad6) | — |
| 10 | ~{RESET} | C15.1, J5.16, R8.1, S2.1, S2.2 (1), U4.7 (NRST) |
