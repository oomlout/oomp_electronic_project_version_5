# Microtouch · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

## ISP0 · AVR programming

MISO, MOSI, SCLK and RESET accompany VCC and ground in the converted netlist.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header/isp`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | ACCELEROMERTER0.10 (NC), ACCELEROMERTER0.11 (NC), ACCELEROMERTER0.2 (GND), ACCELEROMERTER0.3 (NC), ACCELEROMERTER0.4 (IADDR0), ACCELEROMERTER0.5 (GND), C1.2, C2.2, C3.2, C4.-, C5.2, C6.2 and 21 more in the pin evidence |
| 1 | MISO | ACCELEROMERTER0.12 (SDO), U$1.11 (PB3(MISO/PCINT3/PDO)), U$2.4 (DB3), U1.7 (DO) |
| 4 | MOSI | ACCELEROMERTER0.13 (SDI), U$1.10 (PB2(MOSI/PCINT2/PDI)), U$2.3 (DB2), U1.3 (DI) |
| 5 | RESET | R15.2, RESET/BOOT0.B' (S1), U$1.13 (RESET) |
| 3 | SCLK | ACCELEROMERTER0.14 (SCL), U$1.9 (PB1(SCLK/PCINT1)), U$2.2 (DB1), U1.5 (SCK) |
| 2 | VCC | ACCELEROMERTER0.1 (VDD), ACCELEROMERTER0.6 (AVDD), C3.1, C4.+, C5.1, LDO0.5 (VOUT), R3.1, R4.1, R15.1, R16.1, U$1.14 (VCC), U$1.24 (AVCC) and 9 more in the pin evidence |
