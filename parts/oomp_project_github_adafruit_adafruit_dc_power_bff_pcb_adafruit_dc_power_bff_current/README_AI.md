<!-- oomp:reference:start -->
# Adafruit DC Power BFF

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_dc_power_bff_pcb_adafruit_dc_power_bff_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_dc_power_bff_pcb_adafruit_dc_power_bff_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `8dac544a0613cea775795ee2f38972b6eb97ba0ebc3c935a51b52cbbdde13d7b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_power_converter_buck_adafruit` · proposed · machine · 59 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_dc_power_bff_pcb_adafruit_dc_power_bff_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B5) | Module enable | EN reaches IC1 and R1 to the post-diode rail. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B6) | Return | GND connects to the input jacks and the module returns. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | Host row | A0 to A3, SCL, SDA and TX have no second terminal on this board. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B8) | Host supply | Pin 7 takes +5V from IC1. Pin 6 is GND. RX, SCK, MOSI, MISO and 3.3V have no peer. |
<!-- catalogue-blocks:end -->
