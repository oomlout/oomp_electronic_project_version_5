<!-- oomp:reference:start -->
# Teensy View

[Definition](../../config/part_details/oomp_project_github_sparkfun_teensy_view_teensy_view_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_teensy_view_teensy_view_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `a4fd01e068f7df0fcaa91efceaa6e1c1b533431633d591162ad5830fbcdec831`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_host_shield_display_sparkfun` · proposed · machine · 75 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_teensy_view_teensy_view_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B8) | OLED data and control options | Optional unpopulated header. Jumpers select CS on 12, SDIN on 9 or 13, D/C on 7 and reset on 4. Includes ground. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B9) | OLED clock and control options | Optional unpopulated header. Jumpers select CS on 8, SCLK on 1 or 2, D/C on 9 and reset on 3. Includes VCC. |
<!-- catalogue-blocks:end -->
