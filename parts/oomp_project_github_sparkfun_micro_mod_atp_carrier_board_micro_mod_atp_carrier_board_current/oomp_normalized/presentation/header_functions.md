# Micro Mod ATP Carrier Board · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J8 · Supply and reset

VIN, 3.3V, reset and GND are duplicated on both rows.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C5.1, C6.1, C7.1, D7.A, J2.1 (VCC), J3.4, J6.2 (3.3V), J6.74 (3.3V), J9.2, J10.4, J12.1, J16.3 and 7 more in the pin evidence |
| 1 | GND | BT1.-, C1.2, C2.-, C5.2, C6.2, C7.2, C13.2, D1.A, H5.1, J1.GND, J1.GND2 (GND), J2.3 (GND) and 35 more in the pin evidence |
| 4 | VIN | BYP0.2, C1.1, C2.+, C13.1, F2.2, J6.9 (USB_VIN), J9.1, R4.2, R5.2, R10.2, U5.8 (IN) |
| 2 | !RESET | J2.10 (~{RESET}), J6.6 (~{RESET}), J9.3, S1.3 (2), S1.4 (2) |

## J9 · Supply and reset

VIN, 3.3V, reset and GND are duplicated on both rows.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C5.1, C6.1, C7.1, D7.A, J2.1 (VCC), J3.4, J6.2 (3.3V), J6.74 (3.3V), J8.3, J10.4, J12.1, J16.3 and 7 more in the pin evidence |
| 4 | GND | BT1.-, C1.2, C2.-, C5.2, C6.2, C7.2, C13.2, D1.A, H5.1, J1.GND, J1.GND2 (GND), J2.3 (GND) and 35 more in the pin evidence |
| 1 | VIN | BYP0.2, C1.1, C2.+, C13.1, F2.2, J6.9 (USB_VIN), J8.4, R4.2, R5.2, R10.2, U5.8 (IN) |
| 3 | !RESET | J2.10 (~{RESET}), J6.6 (~{RESET}), J8.2, S1.3 (2), S1.4 (2) |

## J11 · USB host

USBHOST_N and USBHOST_P reach the processor. Check D4 and host power.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | BT1.-, C1.2, C2.-, C5.2, C6.2, C7.2, C13.2, D1.A, H5.1, J1.GND, J1.GND2 (GND), J2.3 (GND) and 35 more in the pin evidence |
| 1 | N$7 | D4.C, J4.VBUS |
| 2 | USBHOST_N | J4.D-, J6.37 (USBHOST_D-) |
| 3 | USBHOST_P | J4.D+, J6.35 (USBHOST_D+) |

## J22 · SPI control

SCK and CS only. Data contacts are on J12 and J13.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C5.1, C6.1, C7.1, D7.A, J2.1 (VCC), J3.4, J6.2 (3.3V), J6.74 (3.3V), J8.3, J9.2, J10.4, J12.1 and 7 more in the pin evidence |
| 2 | GND | BT1.-, C1.2, C2.-, C5.2, C6.2, C7.2, C13.2, D1.A, H5.1, J1.GND, J1.GND2 (GND), J2.3 (GND) and 35 more in the pin evidence |
| 4 | SCK | J6.57 (SPI_SCK), J12.4 |
| 3 | !CS! | J6.55 (SPI_~{CS}), J12.3 |

## J13 · SPI and SD

SPI1 shares DAT0 to DAT3. CIPO and COPI need primary SCK and CS from J22.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | CIPO | J6.61 (SPI_SDI), J12.6 |
| 3 | CIPO1/DAT0 | J6.64 (SPI_SDI1/SDIO_DATA0), J12.10 |
| 8 | COPI | J6.59 (SPI_SDO), J12.5 |
| 2 | COPI1 | J6.62 (SPI_SDO1/SDIO_CMD), J12.11 |
| 4 | DAT1 | J6.66 (SDIO_DATA1), J12.9 |
| 5 | DAT2 | J6.68 (SDIO_DATA2), J12.8 |
| 1 | SCK1 | J6.60 (SPI_SCK1/SDIO_CLK), J12.12 |
| 6 | !CS1!/DAT3 | J6.70 (SPI_~{CS1}/SDIO_DATA3), J12.7 |

## J15 · Analog and I/O

A0 and A1 accompany G0, G1, PWM0, PWM1 and G9/G10 differential ADC labels.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | A0 | J6.34 (A0), J14.8 |
| 7 | A1 | J6.38 (A1), J14.7 |
| 2 | G0 | J6.40 (G0/BUS0), J14.2 |
| 1 | G1 | J6.42 (G1/BUS1), J14.1 |
| 3 | G9/ADC_N | J6.65 (G9/ADC_D-/CAM_HSYNC), J14.3 |
| 4 | G10/ADC_P | J6.63 (G10/ADC_D+/CAM_VSYNC), J14.4 |
| 6 | PWM0 | J6.32 (PWM0), J14.6 |
| 5 | PWM1 | J6.47 (PWM1), J14.5 |

## J18 · GPIO access

G2 through G8 and G11 reach the processor socket.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | G2 | J6.44 (G2/BUS2), J17.8 |
| 7 | G3 | J6.46 (G3/BUS3), J17.7 |
| 6 | G4 | J6.48 (G4/BUS4), J17.6 |
| 5 | G5 | J6.73 (G5/BUS5), J17.5 |
| 4 | G6 | J6.71 (G6/BUS6), J17.4 |
| 3 | G7 | J6.69 (G7/BUS7), J17.3 |
| 2 | G8 | J6.67 (G8), J17.2 |
| 1 | G11 | J6.8 (G11), J17.1 |

## J23 · Audio and TX

I2S_CLK, SDI, SDO and WS join MCLK. TX1, RTS1 and CTS1 lack RX1 on this row.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | CTS1 | J6.15 (CTS1), J24.7 |
| 5 | I2S_CLK | J6.50 (AUD_BCLK), J24.5 |
| 3 | I2S_SDI | J6.54 (AUD_IN/CAM_PCLK), J24.3 |
| 2 | I2S_SDO | J6.56 (AUD_OUT/CAM_MCLK), J24.2 |
| 4 | I2S_WS | J6.52 (AUD_LRCLK), J24.4 |
| 1 | MCLK | J6.58 (AUD_MCLK), J24.1 |
| 6 | RTS1 | J6.13 (RTS1), J24.6 |
| 8 | TX1 | J6.17 (TX1), J24.8 |

## J26 · CAN logic and RX

CAN_RXI and CAN_TXO require a transceiver. RX1 and RX2 are receive lines only. D0 and D1 are separate.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | CAN_RXI | J6.41 (CAN-RX), J25.2 |
| 3 | CAN_TXO | J6.43 (CAN-TX), J25.3 |
| 6 | D0 | J6.10 (D0), J25.6 |
| 7 | D1 | J6.18 (D1/CAM_TRIG), J25.7 |
| 8 | GND | BT1.-, C1.2, C2.-, C5.2, C6.2, C7.2, C13.2, D1.A, H5.1, J1.GND, J1.GND2 (GND), J2.3 (GND) and 35 more in the pin evidence |
| 1 | RX1 | J6.19 (RX1), J25.1 |
| 4 | TX2 | J6.22 (TX2), J25.4 |
| 5 | RX2 | J6.20 (RX2), J25.5 |

## J14 · Analog and I/O

A0 and A1 accompany G0, G1, PWM0, PWM1 and G9/G10 differential ADC labels.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | A0 | J6.34 (A0), J15.8 |
| 7 | A1 | J6.38 (A1), J15.7 |
| 2 | G0 | J6.40 (G0/BUS0), J15.2 |
| 1 | G1 | J6.42 (G1/BUS1), J15.1 |
| 3 | G9/ADC_N | J6.65 (G9/ADC_D-/CAM_HSYNC), J15.3 |
| 4 | G10/ADC_P | J6.63 (G10/ADC_D+/CAM_VSYNC), J15.4 |
| 6 | PWM0 | J6.32 (PWM0), J15.6 |
| 5 | PWM1 | J6.47 (PWM1), J15.5 |

## J17 · GPIO access

G2 through G8 and G11 reach the processor socket.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | G2 | J6.44 (G2/BUS2), J18.8 |
| 7 | G3 | J6.46 (G3/BUS3), J18.7 |
| 6 | G4 | J6.48 (G4/BUS4), J18.6 |
| 5 | G5 | J6.73 (G5/BUS5), J18.5 |
| 4 | G6 | J6.71 (G6/BUS6), J18.4 |
| 3 | G7 | J6.69 (G7/BUS7), J18.3 |
| 2 | G8 | J6.67 (G8), J18.2 |
| 1 | G11 | J6.8 (G11), J18.1 |

## J24 · Audio and TX

I2S_CLK, SDI, SDO and WS join MCLK. TX1, RTS1 and CTS1 lack RX1 on this row.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | CTS1 | J6.15 (CTS1), J23.7 |
| 5 | I2S_CLK | J6.50 (AUD_BCLK), J23.5 |
| 3 | I2S_SDI | J6.54 (AUD_IN/CAM_PCLK), J23.3 |
| 2 | I2S_SDO | J6.56 (AUD_OUT/CAM_MCLK), J23.2 |
| 4 | I2S_WS | J6.52 (AUD_LRCLK), J23.4 |
| 1 | MCLK | J6.58 (AUD_MCLK), J23.1 |
| 6 | RTS1 | J6.13 (RTS1), J23.6 |
| 8 | TX1 | J6.17 (TX1), J23.8 |

## J25 · CAN logic and RX

CAN_RXI and CAN_TXO require a transceiver. RX1 and RX2 are receive lines only. D0 and D1 are separate.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | CAN_RXI | J6.41 (CAN-RX), J26.2 |
| 3 | CAN_TXO | J6.43 (CAN-TX), J26.3 |
| 6 | D0 | J6.10 (D0), J26.6 |
| 7 | D1 | J6.18 (D1/CAM_TRIG), J26.7 |
| 8 | GND | BT1.-, C1.2, C2.-, C5.2, C6.2, C7.2, C13.2, D1.A, H5.1, J1.GND, J1.GND2 (GND), J2.3 (GND) and 35 more in the pin evidence |
| 1 | RX1 | J6.19 (RX1), J26.1 |
| 4 | TX2 | J6.22 (TX2), J26.4 |
| 5 | RX2 | J6.20 (RX2), J26.5 |

## J21 · Secondary I2C

SCL1 and SDA1 share both rows with 3.3V and GND.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C5.1, C6.1, C7.1, D7.A, J2.1 (VCC), J3.4, J6.2 (3.3V), J6.74 (3.3V), J8.3, J9.2, J10.4, J12.1 and 7 more in the pin evidence |
| 4 | GND | BT1.-, C1.2, C2.-, C5.2, C6.2, C7.2, C13.2, D1.A, H5.1, J1.GND, J1.GND2 (GND), J2.3 (GND) and 35 more in the pin evidence |
| 1 | SCL1 | J6.53 (I2C_SCL1), J16.1, J19.4 |
| 2 | SDA1 | J6.51 (I2C_SDA1), J16.2, J19.3 |

## J16 · Secondary I2C

SCL1 and SDA1 share both rows with 3.3V and GND.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C5.1, C6.1, C7.1, D7.A, J2.1 (VCC), J3.4, J6.2 (3.3V), J6.74 (3.3V), J8.3, J9.2, J10.4, J12.1 and 7 more in the pin evidence |
| 4 | GND | BT1.-, C1.2, C2.-, C5.2, C6.2, C7.2, C13.2, D1.A, H5.1, J1.GND, J1.GND2 (GND), J2.3 (GND) and 35 more in the pin evidence |
| 1 | SCL1 | J6.53 (I2C_SCL1), J19.4, J21.1 |
| 2 | SDA1 | J6.51 (I2C_SDA1), J19.3, J21.2 |

## J3 · Primary I2C

SCL and SDA accompany I2C_INT, 3.3V and GND. The rows parallel one another.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C5.1, C6.1, C7.1, D7.A, J2.1 (VCC), J6.2 (3.3V), J6.74 (3.3V), J8.3, J9.2, J10.4, J12.1, J16.3 and 7 more in the pin evidence |
| 5 | GND | BT1.-, C1.2, C2.-, C5.2, C6.2, C7.2, C13.2, D1.A, H5.1, J1.GND, J1.GND2 (GND), J2.3 (GND) and 35 more in the pin evidence |
| 1 | I2C_!INT | J6.16 (I2C_~{INT}), J10.1 |
| 2 | SCL | J6.14 (I2C_SCL), J10.2, J20.4 |
| 3 | SDA | J6.12 (I2C_SDA), J10.3, J20.3 |

## J10 · Primary I2C

SCL and SDA accompany I2C_INT, 3.3V and GND. The rows parallel one another.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C5.1, C6.1, C7.1, D7.A, J2.1 (VCC), J3.4, J6.2 (3.3V), J6.74 (3.3V), J8.3, J9.2, J12.1, J16.3 and 7 more in the pin evidence |
| 5 | GND | BT1.-, C1.2, C2.-, C5.2, C6.2, C7.2, C13.2, D1.A, H5.1, J1.GND, J1.GND2 (GND), J2.3 (GND) and 35 more in the pin evidence |
| 1 | I2C_!INT | J3.1, J6.16 (I2C_~{INT}) |
| 2 | SCL | J3.2, J6.14 (I2C_SCL), J20.4 |
| 3 | SDA | J3.3, J6.12 (I2C_SDA), J20.3 |

## J12 · SPI and SD

Both SPI groups reach this row. DAT0 through DAT3 share contacts. Check processor mode.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header/io`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C5.1, C6.1, C7.1, D7.A, J2.1 (VCC), J3.4, J6.2 (3.3V), J6.74 (3.3V), J8.3, J9.2, J10.4, J16.3 and 7 more in the pin evidence |
| 6 | CIPO | J6.61 (SPI_SDI), J13.7 |
| 10 | CIPO1/DAT0 | J6.64 (SPI_SDI1/SDIO_DATA0), J13.3 |
| 5 | COPI | J6.59 (SPI_SDO), J13.8 |
| 11 | COPI1 | J6.62 (SPI_SDO1/SDIO_CMD), J13.2 |
| 9 | DAT1 | J6.66 (SDIO_DATA1), J13.4 |
| 8 | DAT2 | J6.68 (SDIO_DATA2), J13.5 |
| 2 | GND | BT1.-, C1.2, C2.-, C5.2, C6.2, C7.2, C13.2, D1.A, H5.1, J1.GND, J1.GND2 (GND), J2.3 (GND) and 35 more in the pin evidence |
| 4 | SCK | J6.57 (SPI_SCK), J22.4 |
| 12 | SCK1 | J6.60 (SPI_SCK1/SDIO_CLK), J13.1 |
| 7 | !CS1!/DAT3 | J6.70 (SPI_~{CS1}/SDIO_DATA3), J13.6 |
| 3 | !CS! | J6.55 (SPI_~{CS}), J22.3 |

## J2 · SWD debug

SWDCK and SWDIO reach the MicroMod processor with reset, 3.3V and ground.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C5.1, C6.1, C7.1, D7.A, J3.4, J6.2 (3.3V), J6.74 (3.3V), J8.3, J9.2, J10.4, J12.1, J16.3 and 7 more in the pin evidence |
| 3 | GND | BT1.-, C1.2, C2.-, C5.2, C6.2, C7.2, C13.2, D1.A, H5.1, J1.GND, J1.GND2 (GND), J3.5 and 33 more in the pin evidence |
| 5 | GND | BT1.-, C1.2, C2.-, C5.2, C6.2, C7.2, C13.2, D1.A, H5.1, J1.GND, J1.GND2 (GND), J3.5 and 33 more in the pin evidence |
| 9 | GND | BT1.-, C1.2, C2.-, C5.2, C6.2, C7.2, C13.2, D1.A, H5.1, J1.GND, J1.GND2 (GND), J3.5 and 33 more in the pin evidence |
| 4 | SWDCK | J6.21 (SWDCK), TP3.P$1 (1) |
| 2 | SWDIO | J6.23 (SWDIO), TP2.P$1 (1) |
| 6 | unconnected-(J2-SWO-Pad6) | — |
| 10 | !RESET | J6.6 (~{RESET}), J8.2, J9.3, S1.3 (2), S1.4 (2) |
