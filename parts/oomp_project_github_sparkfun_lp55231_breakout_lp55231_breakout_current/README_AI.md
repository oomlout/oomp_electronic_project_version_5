<!-- oomp:reference:start -->
# LP55231 breakout

[Definition](../../config/part_details/oomp_project_github_sparkfun_lp55231_breakout_lp55231_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_lp55231_breakout_lp55231_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `02a6373019616a1453251c4aede3c7f6351abd7ab0e09b0b2aa98f8c5e50103d`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_lighting_led_driver_sparkfun` · proposed · machine · 96 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lp55231_breakout_lp55231_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B11) | LED controller | SCL and SDA reach U1. EN, INT, TRIG, VCC and VOUT also appear. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B12) | RGB output 1 | R, G and B share LED1. Pin 2 returns ground directly. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B13) | RGB output 2 | R, G and B share LED2. Pin 2 returns ground directly. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B14) | RGB output 3 | R, G and B share LED3. Pin 2 returns ground directly. |
<!-- catalogue-blocks:end -->
