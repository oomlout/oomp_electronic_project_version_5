# Electrolama 12-pin SPI TPM A1 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · SPI access

Access the synchronous serial bus · Exposes GND, IRQ, RESET, SPI_CLK, SPI_CS, SPI_MISO, SPI_MOSI and more · connects to IC1 Infineon-SLB9670 / R2 10k

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header/spi_tpm_12`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | GND | C1.2, C2.2, C3.2, IC1.2 (GND), IC1.23 (GND), IC1.32 (GND), IC1.9 (GND) |
| 12 | IRQ | IC1.18 (PIRQ#), R2.2 |
| 8 | RESET | IC1.17 (RESET#), R3.2 |
| 6 | SPI_CLK | IC1.19 (SCLK) |
| 2 | SPI_CS | IC1.20 (TPM_CS#), R1.2 |
| 3 | SPI_MISO | IC1.24 (MISO) |
| 4 | SPI_MOSI | IC1.21 (MOSI) |
| 1 | VDD | C1.1, C2.1, C3.1, IC1.22 (VDD), IC1.8 (VDD), R1.1, R2.1, R3.1 |
| 5 | unconnected-(J1-Pin_5-Pad5) | — |
| 9 | unconnected-(J1-Pin_9-Pad9) | — |
| 10 | unconnected-(J1-Pin_10-Pad10) | — |
| 11 | unconnected-(J1-Pin_11-Pad11) | — |
