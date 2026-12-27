# Spark Fun On Screen Display MAX7456 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Video overlay SPI

SCK, DIN, DOUT and CS reach U3. CLKOUT, LOS, RESET, HSYNC and VSYNC are separate controls and timing lines.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | C1.2, C2.2, C3.2, U3.21 (AVDD), U3.24 (PVDD), U3.3 (DVDD) |
| 2 | CLKOUT | U3.7 (CLKOUT) |
| 4 | DIN | U3.9 (DIN) |
| 6 | DOUT | U3.11 (DOUT) |
| 11 | GND | C1.1, C2.1, C3.1, C4.1, C5.1, J1.BARREL (GND), J1.SPRING (GNDBREAK), J2.BARREL (GND), J2.SPRING (GNDBREAK), R2.2, U3.20 (AGND), U3.23 (PGND) and 1 more in the pin evidence |
| 7 | LOS | U3.12 (LOS) |
| 8 | RESET | U3.19 (~{RESET}) |
| 5 | SCK | U3.10 (SCK) |
| 3 | ~{CS} | U3.8 (~{CS}) |
| 9 | ~{HSYNC} | U3.18 (~{HSYNC}) |
| 10 | ~{VSYNC} | U3.17 (~{VSYNC}) |
