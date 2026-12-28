<!-- block-examples:start -->
# Usb hub · SL2.1A · Example 1

[functional_block_communication_usb_hub_sl2_1a](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · electrolama / elec_fad230

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [pt1 · fad230](../../../oomp_project_github_electrolama_pt1_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fad230&block=B10) | layout_001 | IC2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on fad230 B10">](circuit.svg)

Diagram from fad230 · B10. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| fad230 | IC2 · VDD5 | Local bypass · C10 100n · VUSB to GND (inferred, 1.91 mm) | [B17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fad230&block=B17) |

## Components

[electronic_ic_controller_usb_hub_controller_4_port_sop_16_corechips_sl21a](https://oom.lt/electronic_ic_controller_usb_hub_controller_4_port_sop_16_corechips_sl21a)

First listed board · [fad230 analysis](../../../../parts/oomp_project_github_electrolama_pt1_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_usb_hub_sl2_1a_electrolama_elec_fad230`
<!-- block-examples:end -->
