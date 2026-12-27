<!-- oomp:reference:start -->
# Adafruit Terminal Pi Cowbell for Pico

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_terminal_pi_cowbell_for_pico_adafruit_terminal_pi_cowbell_for_pico_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_terminal_pi_cowbell_for_pico_adafruit_terminal_pi_cowbell_for_pico_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `f9b02d3e9dc62487b526a3560dd228fc860d858b4ddb62c60a8c70e17fe4d0d6`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_adapter_terminal_adafruit` · proposed · machine · 130 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_terminal_pi_cowbell_for_pico_adafruit_terminal_pi_cowbell_for_pico_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | Digital I/O | IO0–15 reach CB1 and terminal groups JP3/4. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B6) | Pico I/O and power | IO16–22, AD0–2, VREF, reset and supply contacts fan out from CB1. |
| [CB1](oomp_normalized/presentation/functional_blocks.html#B8) | Pico terminal adapter | IO0 to IO22 and AD0 to AD2 reach terminal rows alongside VREF, VBUS and VSYS. |
<!-- catalogue-blocks:end -->
