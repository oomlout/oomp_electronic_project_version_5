<!-- oomp:reference:start -->
# Adafruit Cyber Deck Bonnet

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_cyberdeck_pcb_adafruit_cyber_deck_bonnet_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_cyberdeck_pcb_adafruit_cyber_deck_bonnet_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `839a3b0430f5d0bd0e6ef5fd7f5965666ce8a8bde42378797ca644f2eea505ec`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_passive_adapter_raspberry_pi_adafruit` · proposed · machine · 157 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_cyberdeck_pcb_adafruit_cyber_deck_bonnet_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [RPI2](oomp_normalized/presentation/functional_blocks.html#B5) | Pi interface | SPI and UART pass between Pi rows. I²C reaches QT. GPIO18 and GPIO13 feed the two JST branches. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B6) | Pi interface | SPI and UART pass between Pi rows. I²C reaches QT. GPIO18 and GPIO13 feed the two JST branches. |
<!-- catalogue-blocks:end -->
