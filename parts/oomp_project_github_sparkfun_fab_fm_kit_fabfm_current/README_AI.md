<!-- oomp:reference:start -->
# fabfm

[Definition](../../config/part_details/oomp_project_github_sparkfun_fab_fm_kit_fabfm_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_fab_fm_kit_fabfm_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `d1774c225c955b614d1a11656d08537807a2932d296acc3c863aad8fbb638070`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_radio_fm_sparkfun` · proposed · machine · 120 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_fab_fm_kit_fabfm_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B2) | Amplified audio output | Connect the amplified signal through C11 and its ground return. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B7) | Digital I/O | Connect external digital inputs or outputs · Exposes A0, A1, A2, A3, D9, D10, GND · connects to IC2 ATMEGA328P_PDIP_EZ_PB0 |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B8) | I²C access | Connect a controller to the clock and data pair · Exposes 3.3V, AOUT, GND, RST, SCL, SDA · connects to IC2 ATMEGA328P_PDIP_EZ_PB0 / R3 15k |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B9) | Power rails | Exposes GND, RAW |
<!-- catalogue-blocks:end -->
