<!-- oomp:reference:start -->
# Adafruit MCP23017 GPIO Expander

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_mcp23017_pcb_adafruit_mcp23017_gpio_expander_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_mcp23017_pcb_adafruit_mcp23017_gpio_expander_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `d0f25218debbf0e98babee34da91d39e982592f5fff3285cdf4acc9cc504c82e`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_interface_i2c_adafruit` · proposed · machine · 115 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_mcp23017_pcb_adafruit_mcp23017_gpio_expander_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP5](oomp_normalized/presentation/functional_blocks.html#B1) | I²C and control | SCL/SDA and RESET reach IC1. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B9) | Control contacts | A0–2 select the address. INTA and INTB are separate interrupt lines. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B10) | Digital I/O | GPA0 through GPA7 reach IC1. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B11) | Digital I/O | GPB0 through GPB7 reach IC1. Pin 1 follows original copper and schematic. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B12) | Ground access | Shared contacts on GND. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B13) | Ground access | Shared contacts on GND. |
<!-- catalogue-blocks:end -->
