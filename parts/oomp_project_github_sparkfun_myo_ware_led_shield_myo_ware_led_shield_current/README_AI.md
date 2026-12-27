<!-- oomp:reference:start -->
# Myo Ware LED Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_myo_ware_led_shield_myo_ware_led_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_myo_ware_led_shield_myo_ware_led_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `ba582fbf5ac89a2e470b7c56b5763e0adac357ace3843433631eaf11f487c3ae`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_shield_analog_sparkfun` · proposed · machine · 71 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_myo_ware_led_shield_myo_ware_led_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B8) | Sensor supply | +VS and ground reach the +VS bypass branch. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B9) | Muscle sensor | JP1 exposes RAW and SHLD_PWR. JP2 carries SIG and +VS. Both include return. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B10) | Muscle sensor | JP1 exposes RAW and SHLD_PWR. JP2 carries SIG and +VS. Both include return. |
<!-- catalogue-blocks:end -->
