<!-- oomp:reference:start -->
# Sunny Buddy

[Definition](../../config/part_details/oomp_project_github_sparkfun_sunny_buddy_sunny_buddy_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_sunny_buddy_sunny_buddy_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `7bf30350bab30aaea510a6b23b74f438b7cf5c4b97313ae4fb6734b8a5df5617`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_battery_charger_sparkfun` · proposed · machine · 76 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_sunny_buddy_sunny_buddy_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B1) | Sense resistor | Two contacts across R1. Check the shunt before using the sense path. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B23) | Battery rail | V_BATT and ground. Check JP3. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B24) | Charge status | SET, CHRG and FAULT reach the setup and status branches. |
<!-- catalogue-blocks:end -->
