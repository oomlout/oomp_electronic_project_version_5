<!-- oomp:reference:start -->
# MCP73871 Solar

[Definition](../../config/part_details/oomp_project_github_adafruit_usb_dc_solar_lithium_ion_polymer_charger_mcp73871_solar_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_usb_dc_solar_lithium_ion_polymer_charger_mcp73871_solar_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `3eb933bd320cc2e24e72dd4105ceb7a6616ba8b0e4ae6b35a86f56429a30f3d4`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_battery_solar_charger_adafruit` · partial · machine · 79 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | D2 lands outside the board. Original Eagle terminal groups require a readable source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_usb_dc_solar_lithium_ion_polymer_charger_mcp73871_solar_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B18) | Cell access | BATT to IC1. GND to IC1. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B19) | VCC supply | GND to IC1. VCC to IC1. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B20) | Load output | GND to IC1. Net-(IC1-OUT1) to IC1. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B21) | Charge status | STAT1/LBO and STAT2 share IC1. Check indicator loads. |
<!-- catalogue-blocks:end -->
