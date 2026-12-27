# Tiny FPGA A Programmer · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · PIC GPIO

GND and +3V3 accompany RA5, RA4, RC0 and RC1. The last pair shares J3 programming data and clock. VPP is absent.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2 (~_2), C2.2 (~_2), C3.2 (~_2), C4.1 (~_1), J1.5 (GND_5), J1.6 (Shield_6), J2.4 (P4_4), J3.3 (P3_3), U1.13 (Vss_13), U2.2 (GND_2) |
| 2 | +3V3 | C2.1 (~_1), C3.1 (~_1), J3.2 (P2_2), U1.16 (Vdd_16), U2.4 (NC_4), U2.5 (VOUT_5) |
| 3 | RA5 | U1.1 (RA5_1) |
| 4 | RA4 | U1.2 (RA4_2) |
| 5 | ICSPDAT | J3.4 (P4_4), U1.9 (ICSPDAT/RC0_9) |
| 6 | ICSPCLK | J3.5 (P5_5), U1.8 (ICSPCLK/RC1_8) |

## J3 · PIC programming

VPP reaches U1 MCLR. ICSPDAT and ICSPCLK share RC0 and RC1 with J4. Pins 2 and 3 carry +3V3 and GND. Pin 6 is isolated.

[Highlight B5](functional_blocks.html#B5) · Physical role `programming/debug_port`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VPP | U1.3 (!MCLR_3) |
| 2 | +3V3 | C2.1 (~_1), C3.1 (~_1), J4.2 (P2_2), U1.16 (Vdd_16), U2.4 (NC_4), U2.5 (VOUT_5) |
| 3 | GND | C1.2 (~_2), C2.2 (~_2), C3.2 (~_2), C4.1 (~_1), J1.5 (GND_5), J1.6 (Shield_6), J2.4 (P4_4), J4.1 (P1_1), U1.13 (Vss_13), U2.2 (GND_2) |
| 4 | ICSPDAT | J4.5 (P5_5), U1.9 (ICSPDAT/RC0_9) |
| 5 | ICSPCLK | J4.6 (P6_6), U1.8 (ICSPCLK/RC1_8) |
| 6 | unconnected-(J3-P6-Pad6) | — |

## J2 · Target JTAG

All four sites expose TMS, TCK, TDI, GND and TDO in order. U1 RC5 through RC2 carry the four signals.

[Highlight B6](functional_blocks.html#B6) · Physical role `programming/debug_port`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(J2-P1) | U1.4 (RC5_4) |
| 2 | Net-(J2-P2) | U1.5 (RC4_5) |
| 3 | Net-(J2-P3) | U1.6 (RC3_6) |
| 4 | GND | C1.2 (~_2), C2.2 (~_2), C3.2 (~_2), C4.1 (~_1), J1.5 (GND_5), J1.6 (Shield_6), J3.3 (P3_3), J4.1 (P1_1), U1.13 (Vss_13), U2.2 (GND_2) |
| 5 | Net-(J2-P5) | U1.7 (RC2_7) |
