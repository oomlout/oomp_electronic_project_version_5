<!-- block-examples:start -->
# Trusted platform module · Infineon-SLB9665 · Example 1

[functional_block_security_trusted_platform_module_lpc_slb9665](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · electrolama / elec_79e3a5

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [TPM Module 14 Pin LPC · 79e3a5](../../../oomp_project_github_electrolama_tpm_modules_tpm_module_14pin_lpc_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=79e3a5&block=B1) | layout_001 | IC1, C1, C2, C3, C4, C5, C6, R1, R2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 79e3a5 B1">](circuit.svg)

Diagram from 79e3a5 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 79e3a5 | IC1 · VDD | Local bypass · C1 4u7 · VDD to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=79e3a5&block=B1) |
| 79e3a5 | IC1 · VDD | Local bypass · C2 100n · VDD to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=79e3a5&block=B1) |
| 79e3a5 | IC1 · VDD | Local bypass · C3 100n · VDD to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=79e3a5&block=B1) |
| 79e3a5 | IC1 · VDD | Local bypass · C4 100n · VDD to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=79e3a5&block=B1) |
| 79e3a5 | IC1 · VDD | Local bypass · C5 100n · VDD to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=79e3a5&block=B1) |
| 79e3a5 | IC1 · VDD | Local bypass · C6 100n · VDD to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=79e3a5&block=B1) |

## Components

[electronic_ic_trusted_platform_module_trusted_platform_module_qfn_32_5_mm_x_5_mm_infineon_slb9665](https://oom.lt/electronic_ic_trusted_platform_module_trusted_platform_module_qfn_32_5_mm_x_5_mm_infineon_slb9665), [electronic_capacitor_0402_4_7_micro_farad](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_resistor_0402_10000_ohm](https://oom.lt/electronic_resistor_0402_10000_ohm), [electronic_resistor_0402_10000_ohm](https://oom.lt/electronic_resistor_0402_10000_ohm)

First listed board · [79e3a5 analysis](../../../../parts/oomp_project_github_electrolama_tpm_modules_tpm_module_14pin_lpc_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_security_trusted_platform_module_lpc_slb9665_electrolama_elec_79e3a5`
<!-- block-examples:end -->
