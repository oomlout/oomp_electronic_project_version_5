<!-- oomp:reference:start -->
# Myo Ware Cable Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_myo_ware_cable_shield_myo_ware_cable_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_myo_ware_cable_shield_myo_ware_cable_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `c85312f89fafa0bb05dfb6ebdfb3edc30f9b7a65afc68afffb9c4054aa10efd3`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_passive_adapter_sensor_sparkfun` · proposed · machine · 18 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_myo_ware_cable_shield_myo_ware_cable_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | Raw row | RAW, SHIELD and GND pass between these two rows. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B3) | Raw row | RAW, SHIELD and GND pass between these two rows. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B4) | Sensor cable | Pins 1, 2 and 3 reach RIGHT, LEFT and SLEEVE as VREF, END and MID. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B5) | Signal row | VCC, GND and SIG pass between these two rows. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B6) | Signal row | VCC, GND and SIG pass between these two rows. |
<!-- catalogue-blocks:end -->
