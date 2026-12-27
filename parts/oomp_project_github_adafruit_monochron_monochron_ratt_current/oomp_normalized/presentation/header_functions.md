# Monochron Ratt · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** split or absent net GND at BAT0.- · split or absent net Net-(BAT0-+1) at BAT0.+2 · unexpected copper BAT0.+1 · split or absent net +9V at C1.1 · missing pad C2.+ · split or absent net +9V at C2.+ · missing pad C2.- · split or absent net GND at C2.- · missing pad C3.2 · split or absent net GND at C3.2 · missing pad C3.1 · split or absent net VCC at C3.1 · missing pad C4.- · split or absent net GND at C4.- · missing pad C4.+ · split or absent net VCC at C4.+ · split or absent net Net-(C5-Pad1) at C5.1 · split or absent net RST at C5.2 · split or absent net Net-(D1-PadA) at D1.A · split or absent net ALARM_SW at IC1.9 · split or absent net DB0 at IC1.14 · split or absent net DB1 at IC1.15 · split or absent net DB2 at IC1.16 · split or absent net DB4 at IC1.6 · split or absent net DB5 at IC1.11 · split or absent net DB6 at IC1.12 · split or absent net DB7 at IC1.13 · split or absent net GND at IC1.22 · split or absent net GND at IC1.8 · split or absent net LCD_CS0 at IC1.23 · split or absent net LCD_RS at IC1.10 · split or absent net MISO at IC1.18 · split or absent net MOSI at IC1.17 · split or absent net PC1 at IC1.24 · split or absent net SCK at IC1.19 · split or absent net SCL at IC1.28 · split or absent net SDA at IC1.27 · split or absent net SPK at IC1.26 · split or absent net SWITCHES at IC1.25 · split or absent net VCC at IC1.20 · split or absent net VCC at IC1.21 · split or absent net VCC at IC1.7 · split or absent net +9V at IC2.3 · split or absent net GND at IC2.2 · split or absent net +9V at IC2'0.1 · split or absent net GND at IC2'0.2 · split or absent net VCC at IC2'0.3 · split or absent net GND at IC3.4 · split or absent net Net-(BAT0-+1) at IC3.3 · split or absent net SCL at IC3.6 · split or absent net SDA at IC3.5 · split or absent net VCC at IC3.8 · split or absent net GND at ISP0.6 · split or absent net MOSI at ISP0.4 · split or absent net RST at ISP0.5 · split or absent net SCK at ISP0.3 · split or absent net VCC at ISP0.2 · missing pad J1.RING · split or absent net GND at J1.RING · missing pad J1.RING_SW · split or absent net GND at J1.RING_SW · missing pad J1.TIP · split or absent net Net-(D1-PadA) at J1.TIP · split or absent net GND at JP1.8 · split or absent net LCD_CS1 at JP1.4 · split or absent net PD3 at JP1.5 · split or absent net RST at JP1.1 · split or absent net RXD at JP1.2 · split or absent net TXD at JP1.3 · split or absent net VCC at JP1.7 · split or absent net GND at JP2.8 · split or absent net LCD_CS0 at JP2.9 · split or absent net MISO at JP2.4 · split or absent net MOSI at JP2.3 · split or absent net PC1 at JP2.10 · split or absent net SCK at JP2.5 · split or absent net SCL at JP2.14 · split or absent net SDA at JP2.13 · split or absent net SPK at JP2.12 · split or absent net SWITCHES at JP2.11 · split or absent net VCC at JP2.6 · split or absent net VCC at JP2.7 · split or absent net GND at JP3.1 · split or absent net Net-(C5-Pad1) at JP3.6 · split or absent net TXD at JP3.5 · unexpected copper JP3.2 · split or absent net VCC at LED1.A · split or absent net Net-(IC3-X1) at Q1.2 · split or absent net Net-(IC3-X2) at Q1.1 · split or absent net VCC at R2.1 · split or absent net A at R2'0.2 · split or absent net PD3 at R2'0.1 · split or absent net VCC at R3.2 · split or absent net Net-(S2-P) at R4.1 · split or absent net SWITCHES at R4.2 · split or absent net GND at R6.1 · split or absent net Net-(S3-P) at R6.2 · split or absent net ALARM_SW at R7.2 · split or absent net VCC at R8.2 · split or absent net VCC at R9.1 · split or absent net RST at R10.2 · split or absent net VCC at R10.1 · split or absent net GND at S1.2 · split or absent net SWITCHES at S1.1 · split or absent net Net-(S2-P) at S2.1 · split or absent net GND at S3.2 · split or absent net Net-(S3-P) at S3.1 · split or absent net GND at SP1.P$1 · split or absent net ALARM_SW at SW1.2 · split or absent net GND at SW1.1 · unexpected copper SW1.MT2 · split or absent net Net-(U$1-VO) at TM1.S · split or absent net A at U$1.19 · split or absent net DB0 at U$1.7 · split or absent net DB1 at U$1.8 · split or absent net DB2 at U$1.9 · split or absent net DB3 at U$1.10 · split or absent net DB4 at U$1.11 · split or absent net DB5 at U$1.12 · split or absent net DB6 at U$1.13 · split or absent net DB7 at U$1.14 · split or absent net GND at U$1.1 · split or absent net GND at U$1.20 · split or absent net LCD_CS0 at U$1.15 · split or absent net LCD_CS1 at U$1.16 · split or absent net LCD_RS at U$1.4 · split or absent net MISO at U$1.6 · split or absent net Net-(U$1-VO) at U$1.3 · split or absent net SCK at U$1.5 · split or absent net VCC at U$1.17 · split or absent net VCC at U$1.2 · split or absent net VEE at U$1.18 · terminal difference GND [('BAT0', '-'), ('C2', '-'), ('C3', '2'), ('C4', '-'), ('IC1', '22'), ('IC1', '8'), ('IC2', '2'), ("IC2'0", '2'), ('IC3', '4'), ('ISP0', '6'), ('J1', 'RING'), ('J1', 'RING_SW'), ('JP1', '8'), ('JP2', '8'), ('JP3', '1'), ('R6', '1'), ('S1', '1'), ('S1', '2'), ('S3', '2'), ('SP1', 'P$1'), ('SW1', '1'), ('U$1', '1'), ('U$1', '20')] · terminal difference Net-(BAT0-+1) [('BAT0', '+2'), ('IC3', '3')] · terminal difference +9V [('C1', '1'), ('C2', '+'), ('IC2', '3'), ("IC2'0", '1'), ('S2', '1')] · terminal difference VCC [('C3', '1'), ('C4', '+'), ('IC1', '2'), ('IC1', '20'), ('IC1', '21'), ('IC1', '7'), ("IC2'0", '3'), ('IC3', '2'), ('IC3', '8'), ('ISP0', '1'), ('ISP0', '2'), ('JP1', '4'), ('JP1', '7'), ('JP2', '6'), ('JP2', '7'), ('JP3', '4'), ('LED1', 'A'), ('R10', '1'), ('R2', '1'), ("R2'0", '2'), ('R3', '2'), ('R8', '1'), ('R8', '2'), ('R9', '1'), ('SP1', 'P$2'), ('SW1', '2'), ('TM1', 'E'), ('U$1', '17'), ('U$1', '2')] · terminal difference Net-(C5-Pad1) [('C5', '1'), ('JP3', '6')] · terminal difference RST [('C5', '2'), ('ISP0', '5'), ('JP1', '1'), ('R10', '2')] · terminal difference Net-(D1-PadA) [('D1', 'A'), ('J1', 'TIP')] · terminal difference ALARM_SW [('IC1', '9'), ('R7', '2'), ('SW1', '2')] · terminal difference DB0 [('IC1', '14'), ('U$1', '7')] · terminal difference DB1 [('IC1', '15'), ('IC1', '4'), ('U$1', '8')] · terminal difference DB2 [('IC1', '16'), ('JP1', '11'), ('U$1', '9')] · terminal difference DB4 [('IC1', '6'), ('U$1', '11')] · terminal difference DB5 [('IC1', '11'), ('JP2', '2'), ('U$1', '12')] · terminal difference DB6 [('IC1', '12'), ('R3', '2'), ('U$1', '13')] · terminal difference DB7 [('IC1', '13'), ('R3', '1'), ('U$1', '14')] · terminal difference LCD_CS0 [('IC1', '23'), ('JP2', '9'), ('U$1', '15')] · terminal difference LCD_CS1 [('JP1', '4'), ('JP2', '1'), ('U$1', '16')] · terminal difference LCD_RS [('IC1', '10'), ('U$1', '4')] · terminal difference MISO [('IC1', '18'), ('IC1', '2'), ('IC2', '1'), ('IC3', '2'), ('JP1', '4'), ('JP2', '4'), ('JP3', '4'), ("R2'0", '2'), ('R8', '1'), ('SP1', 'P$2'), ('SW1', '2'), ('TM1', 'E'), ('U$1', '6')] · terminal difference MOSI [('IC1', '17'), ('IC1', '5'), ('ISP0', '4'), ('JP2', '3'), ('R5', '1')] · terminal difference PC1 [('IC1', '24'), ('JP2', '10')] · terminal difference PD3 [('JP1', '5'), ('R1', '1'), ("R2'0", '1'), ('R5', '1')] · terminal difference RXD [('IC2', '1'), ('IC3', '2'), ('ISP0', '1'), ('JP1', '2'), ('JP1', '4'), ("R2'0", '2'), ('R8', '1'), ('SP1', 'P$2'), ('SW1', '2'), ('TM1', 'E')] · terminal difference SCK [('IC1', '19'), ('ISP0', '3'), ('JP2', '5'), ('U$1', '5')] · terminal difference SCL [('IC1', '28'), ('IC3', '6'), ('JP2', '14'), ('R6', '1')] · terminal difference SDA [('IC1', '2'), ('IC1', '27'), ('IC2', '1'), ('IC3', '2'), ('IC3', '5'), ('ISP0', '1'), ('JP1', '4'), ('JP2', '13'), ('JP3', '4'), ("R2'0", '2'), ('SP1', 'P$2'), ('SW1', '2'), ('TM1', 'E')] · terminal difference SPK [('IC1', '2'), ('IC1', '26'), ('IC2', '1'), ('IC3', '2'), ('ISP0', '1'), ('JP1', '4'), ('JP2', '12'), ('JP3', '4'), ("R2'0", '2'), ('R8', '1'), ('SW1', '2'), ('TM1', 'E')] · terminal difference SWITCHES [('IC1', '25'), ('JP1', '13'), ('JP2', '11'), ('R4', '2'), ('S1', '1')] · terminal difference TXD [('JP1', '3'), ('JP3', '5')] · terminal difference Net-(IC3-X1) [("IC2'0", '1'), ('Q1', '2'), ('R7', '2')] · terminal difference Net-(IC3-X2) [('IC1', '2'), ('IC2', '1'), ('ISP0', '1'), ('JP1', '4'), ('JP3', '4'), ('Q1', '1'), ("R2'0", '2'), ('R8', '1'), ('SP1', 'P$2'), ('SW1', '2'), ('TM1', 'E')] · terminal difference Net-(LED1-C) [('Q1', '1')] · terminal difference DB3 [('R5', '2'), ('U$1', '10')] · terminal difference A [('JP3', '1'), ("R2'0", '2'), ('U$1', '19')] · terminal difference Net-(S2-P) [('R1', '2'), ('R4', '1'), ('S2', '1')] · terminal difference Net-(S3-P) [('IC1', '5'), ('R1', '1'), ('R6', '2'), ('S3', '1')] · terminal difference Net-(U$1-VO) [('TM1', 'S'), ('U$1', '3')] · terminal difference VEE [('IC1', '2'), ('IC2', '1'), ('IC3', '2'), ('ISP0', '1'), ('JP1', '4'), ('JP3', '4'), ("R2'0", '2'), ('R8', '1'), ('SP1', 'P$2'), ('SW1', '2'), ('U$1', '18')] · unmapped nets ['A', 'DB6', 'DB7', 'LCD_CS1', 'N$148', 'N$149', 'N$15', 'N$39', 'N$4', 'SCL', 'SDA', 'SPK', 'VEE'] · Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. · Restore a matching editable source pair. IC2 and IC2'0 both connect +9V to VCC through different regulator packages. Verify population.

## JP1 · LCD and serial

Export shows RXD, TXD, RST, DB0, DB4 to DB7, LCD_CS1 and LCD_RS with alarm and PD3.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | ALARM_SW | IC1.9 (PB6(XTAL1/TOSC1/PCI6)), R7.2, SW1.2 (P) |
| 14 | DB0 | IC1.14 ((PCI0/ICP/CLKO)PB0), U$1.7 (DB0) |
| 6 | DB4 | IC1.6 ((PCI20/XCK/T0)PD4), U$1.11 (DB4) |
| 11 | DB5 | IC1.11 ((PCI21/T1/OC0B)PD5), U$1.12 (DB5) |
| 12 | DB6 | IC1.12 ((PCI22/AIN0OC0A)PD6), U$1.13 (DB6) |
| 13 | DB7 | IC1.13 ((PCI23/AIN1)PD7), U$1.14 (DB7) |
| 8 | GND | BAT0.-, C1.2, C2.-, C3.2, C4.-, IC1.22 (AGND), IC1.8 (GND), IC2.2 (GND), IC2'0.2 (GND), IC3.4 (GND), ISP0.6, J1.RING and 12 more in the pin evidence |
| 4 | LCD_CS1 | IC1.4 ((PCI18/INT0)PD2), U$1.16 (CS1) |
| 10 | LCD_RS | IC1.10 (PB7(XTAL2/TOSC2/PCI7)), U$1.4 (RS) |
| 5 | PD3 | IC1.5 ((PCI19/INT1/OC2B)PD3), R2'0.1 |
| 1 | RST | C5.2, IC1.1 (PC6(/RESET/PCI14)), ISP0.5, R10.2 |
| 2 | RXD | IC1.2 ((PCI16/RXD)PD0), JP3.4 |
| 3 | TXD | IC1.3 ((PCI17/TXD)PD1), JP3.5 |
| 7 | VCC | C3.1, C4.+, IC1.20 (AVCC), IC1.21 (AREF), IC1.7 (VCC), IC2.1 (VO), IC2'0.3 (VO), IC3.8 (VCC), ISP0.2, JP2.6, JP2.7, LED1.A and 7 more in the pin evidence |

## JP2 · LCD and buses

Export shows SDA and SCL at IC3. LCD shares MISO and SCK. R1 links MOSI to DB3. DB1, DB2 and LCD_CS0 also reach this row.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DB1 | IC1.15 ((PCI1/OC1A/OC1S)PB1), U$1.8 (DB1) |
| 2 | DB2 | IC1.16 ((PCI2/SS/OC1B)PB2), U$1.9 (DB2) |
| 8 | GND | BAT0.-, C1.2, C2.-, C3.2, C4.-, IC1.22 (AGND), IC1.8 (GND), IC2.2 (GND), IC2'0.2 (GND), IC3.4 (GND), ISP0.6, J1.RING and 12 more in the pin evidence |
| 9 | LCD_CS0 | IC1.23 ((PCI8/ADC0)PC0), U$1.15 (CS0) |
| 4 | MISO | IC1.18 ((PCI4/MISO)PB4), ISP0.1, U$1.6 (E) |
| 3 | MOSI | IC1.17 ((PCI3/MOSI/OC2A)PB3), ISP0.4, R1.1 |
| 10 | PC1 | IC1.24 ((PCI9/ADC1)PC1) |
| 5 | SCK | IC1.19 ((PCI5/SCK)PB5), ISP0.3, U$1.5 (RW) |
| 14 | SCL | IC1.28 ((PCI13/ADC5/SCL)PC5), IC3.6 (SCL), R9.2 |
| 13 | SDA | IC1.27 ((PCI12/ADC4/SDA)PC4), IC3.5 (SDA), R8.1 |
| 12 | SPK | IC1.26 ((PCI11/ADC3)PC3), SP1.P$2 (-) |
| 11 | SWITCHES | IC1.25 ((PCI10/ADC2)PC2), R3.1, R4.2, S1.1 (P) |
| 6 | VCC | C3.1, C4.+, IC1.20 (AVCC), IC1.21 (AREF), IC1.7 (VCC), IC2.1 (VO), IC2'0.3 (VO), IC3.8 (VCC), ISP0.2, JP1.7, LED1.A, R2.1 and 6 more in the pin evidence |
| 7 | VCC | C3.1, C4.+, IC1.20 (AVCC), IC1.21 (AREF), IC1.7 (VCC), IC2.1 (VO), IC2'0.3 (VO), IC3.8 (VCC), ISP0.2, JP1.7, LED1.A, R2.1 and 6 more in the pin evidence |

## JP3 · FTDI serial

Export shows RXD, TXD, ground and pin 6 coupled through C5 to reset. Pins 2 and 3 are open.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | BAT0.-, C1.2, C2.-, C3.2, C4.-, IC1.22 (AGND), IC1.8 (GND), IC2.2 (GND), IC2'0.2 (GND), IC3.4 (GND), ISP0.6, J1.RING and 12 more in the pin evidence |
| 6 | Net-(C5-Pad1) | C5.1 |
| 4 | RXD | IC1.2 ((PCI16/RXD)PD0), JP1.2 |
| 5 | TXD | IC1.3 ((PCI17/TXD)PD1), JP1.3 |
| 2 | unconnected-(JP3-Pad2) | — |
| 3 | unconnected-(JP3-Pad3) | — |

## ISP0 · AVR programming

SCK, MISO, MOSI and reset reach the AVR with supply and ground in the exported schematic.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | BAT0.-, C1.2, C2.-, C3.2, C4.-, IC1.22 (AGND), IC1.8 (GND), IC2.2 (GND), IC2'0.2 (GND), IC3.4 (GND), J1.RING, J1.RING_SW and 12 more in the pin evidence |
| 1 | MISO | IC1.18 ((PCI4/MISO)PB4), JP2.4, U$1.6 (E) |
| 4 | MOSI | IC1.17 ((PCI3/MOSI/OC2A)PB3), JP2.3, R1.1 |
| 5 | RST | C5.2, IC1.1 (PC6(/RESET/PCI14)), JP1.1, R10.2 |
| 3 | SCK | IC1.19 ((PCI5/SCK)PB5), JP2.5, U$1.5 (RW) |
| 2 | VCC | C3.1, C4.+, IC1.20 (AVCC), IC1.21 (AREF), IC1.7 (VCC), IC2.1 (VO), IC2'0.3 (VO), IC3.8 (VCC), JP1.7, JP2.6, JP2.7, LED1.A and 7 more in the pin evidence |
