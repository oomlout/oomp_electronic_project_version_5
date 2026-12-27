<!-- oomp:reference:start -->
# Adafruit Power Boost Shield

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_power_boost_500_shield_pcb_adafruit_power_boost_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_power_boost_500_shield_pcb_adafruit_power_boost_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `cdd7f016200ca62a83674e31c1d73ee53a69a65756833e99b0d4afd394dcdb28`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_power_shield_boost_adafruit` · proposed · machine · 147 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_power_boost_500_shield_pcb_adafruit_power_boost_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U2](oomp_normalized/presentation/functional_blocks.html#B17) | Arduino boosted supply | U4 feeds the 5 V path through F1 and D1. Check R2 for battery sensing on A0 to A5. |
| [ANALOG0](oomp_normalized/presentation/functional_blocks.html#B19) | Battery monitor | SJ1–6 can select an A0–5 contact via R2 to VBAT. |
<!-- catalogue-blocks:end -->
