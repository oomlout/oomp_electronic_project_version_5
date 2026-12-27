<!-- oomp:reference:start -->
# Qwiic Shield for Teensy

[Definition](../../config/part_details/oomp_project_github_sparkfun_qwiic_shield_for_teensy_qwiic_shield_for_teensy_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_qwiic_shield_for_teensy_qwiic_shield_for_teensy_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `5d755cffc5567f8441c17cb5072f04e597b6147d0c2682839a20cdfae2d58d41`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_passive_adapter_i2c_sparkfun` · proposed · machine · 70 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_shield_for_teensy_qwiic_shield_for_teensy_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J6](oomp_normalized/presentation/functional_blocks.html#B4) | Alternate supply | Pin 2 feeds D1 anode. Pin 1 returns ground. Check D1_BP0 and the 3V isolation link. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B5) | Teensy host | SDA and SCL reach Qwiic. S1 takes PROG to ground. The host 3V feed uses an isolation link. |
<!-- catalogue-blocks:end -->
