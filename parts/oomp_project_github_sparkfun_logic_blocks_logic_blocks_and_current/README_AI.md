<!-- oomp:reference:start -->
# logic Blocks AND

[Definition](../../config/part_details/oomp_project_github_sparkfun_logic_blocks_logic_blocks_and_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_logic_blocks_logic_blocks_and_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `bb971943ee787d8a1ccc274fc68997b998be9ef4b74616274d1c1f8a3f1cb67c`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_logic_and_sparkfun` · proposed · machine · 24 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_logic_blocks_logic_blocks_and_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B4) | Logic A | Pin 2 feeds U1 A. Pins 1 and 3 carry VCC and GND. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | Logic B | Pin 2 feeds U1 B. Pins 1 and 3 carry VCC and GND. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B6) | Logic Y | Pin 2 takes filtered Y via R2. Pins 1 and 3 carry VCC and GND. |
<!-- catalogue-blocks:end -->
