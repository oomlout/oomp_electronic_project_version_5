<!-- oomp:reference:start -->
# LED Ring Coder

[Definition](../../config/part_details/oomp_project_github_sparkfun_led_ring_coder_breakout_led_ring_coder_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_led_ring_coder_breakout_led_ring_coder_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `5e52d36ff6ca0e7bfeae9d54d74ebbc5b2d2900a181b200ec8eb8afc6936e8e6`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_lighting_led_ring_sparkfun` · proposed · machine · 121 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_led_ring_coder_breakout_led_ring_coder_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B21) | Ring shift control | DAT enters IC1. CLK, LATCH, EN and CLEAR reach both registers. Check JP7 and JP10. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B22) | Encoder and RGB | A, B and SWITCH reach U1. BLUE, GREEN and RED pass R17, R18 and R19. |
<!-- catalogue-blocks:end -->
