<!-- atlas-category:start -->
# USB receptacle · Adafruit TFP401 to 40pin TFT

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0099 · 4f78bc

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_tfp401_hdmi_to_40_pin_tft_pcb_adafruit_tfp401_to_40pin_tft_current/README.md) · [Board pattern](../../../board_pattern_display_hdmi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_tfp401_hdmi_to_40_pin_tft_pcb_adafruit_tfp401_to_40pin_tft_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| X2 | microUSB | D+ → D+, D- → D-, GND → GND, VBUS → VIN, BASE@1 → GND, BASE@2 → GND, SPRT@1 → GND, SPRT@2 → GND, SPRT@3 → GND, SPRT@4 → GND | USB connector candidate with data pair | [B45](../../../functional_block_connector_usb/example/example_0061/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
