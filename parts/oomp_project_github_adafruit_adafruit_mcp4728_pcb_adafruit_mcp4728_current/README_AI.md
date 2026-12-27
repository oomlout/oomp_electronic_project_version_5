<!-- oomp:reference:start -->
# Adafruit MCP4728

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_mcp4728_pcb_adafruit_mcp4728_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_mcp4728_pcb_adafruit_mcp4728_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `5b2ea0ae86558d5f1212fbda525c4bd20e470568e4102e077d615d5b498f6873`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_analog_dac_adafruit` · proposed · machine · 48 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_mcp4728_pcb_adafruit_mcp4728_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | DAC control | SCL and SDA reach IC1. Pin 5 reaches LDAC and pin 6 reaches RDY. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B4) | DAC outputs | Pins 2 through 5 take VOUTA to VOUTD. Pin 1 is ground and pin 6 VCC. |
<!-- catalogue-blocks:end -->
