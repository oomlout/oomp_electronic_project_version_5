<!-- block-examples:start -->
# Gnss · FGPMMOPA6H · Example 1

[functional_block_communication_gnss_fgpmmopa6h](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_53b5b4

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Ultimate GPS USB C · 53b5b4](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_usb_c_current/README.md#inside-the-board) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4&block=B12) | [layout_001](layout_001/README.md) | U1 | proposed |
| [Adafruit Ultimate GPS USB Micro B · 300ec9](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_usb_micro_b_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=300ec9&block=B8) | [layout_002](layout_002/README.md) | U1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 53b5b4 B12">](circuit.svg)

Diagram from 53b5b4 · B12. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 53b5b4 | U1 · VCC | Local bypass · C1 0.1uF · 3.3V to GND (inferred, 2.04 mm) | [B17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4&block=B17) |
| 53b5b4 | U1 · VCC | Local bypass · C2 10uF · 3.3V to GND (inferred, 2.80 mm) | [B18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4&block=B18) |
| 300ec9 | U1 · VCC | Local bypass · C1 0.1uF · 3.3V to GND (inferred, 2.04 mm) | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=300ec9&block=B13) |
| 300ec9 | U1 · VCC | Local bypass · C2 10uF · 3.3V to GND (inferred, 2.80 mm) | [B14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=300ec9&block=B14) |

## Components

FGPMMOPA6H

First listed board · [53b5b4 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_usb_c_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_gnss_fgpmmopa6h_adafruit_adaf_53b5b4`
<!-- block-examples:end -->
