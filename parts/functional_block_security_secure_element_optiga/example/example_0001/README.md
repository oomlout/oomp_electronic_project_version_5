<!-- block-examples:start -->
# Secure element · OPTIGA_TRUST_X · Example 1

[functional_block_security_secure_element_optiga](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_7380fd_b1

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Infineon Trust M · 7380fd](../../../oomp_project_github_adafruit_adafruit_infineon_trust_m_pcb_adafruit_infineon_trust_m_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7380fd&block=B1) | layout_001 | IC1, C1, C2 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 7380fd B1">](circuit.svg)

Diagram from 7380fd · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 7380fd | IC1 · VCC | Local bypass · C1 0.1uF · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7380fd&block=B1) |
| 7380fd | IC1 · VCC | Local bypass · C2 10uF · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7380fd&block=B1) |

## Components

OPTIGA_TRUST_X, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [7380fd analysis](../../../../parts/oomp_project_github_adafruit_adafruit_infineon_trust_m_pcb_adafruit_infineon_trust_m_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_security_secure_element_optiga_adafruit_adaf_7380fd_b1`
<!-- block-examples:end -->
