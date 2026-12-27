<!-- oomp:reference:start -->
# Lumenati 90 R

[Definition](../../config/part_details/oomp_project_github_sparkfun_lumenati_90_r_lumenati_90_r_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_lumenati_90_r_lumenati_90_r_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `26eca7d7a76d89ae26cc8be0b1585577eea03f9598999c560ce6c91222504bdb`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_lighting_addressable_led_sparkfun` · proposed · machine · 36 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lumenati_90_r_lumenati_90_r_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B6) | LED chain input | CI and DI reach U1 clock and data inputs alongside +5V and GND. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B7) | LED chain output | CO and DO reach JP1 and JP2 respectively. The clock and data path depends on link configuration. |
<!-- catalogue-blocks:end -->
