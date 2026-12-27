<!-- oomp:reference:start -->
# esp32 thing

[Definition](../../config/part_details/oomp_project_github_sparkfun_esp32_thing_esp32_thing_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_esp32_thing_esp32_thing_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `00ab4146e97dacf42e486eeecf46250ad98a4a4faa27d43e42bf055e2fd671ef`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_esp32_sparkfun` · proposed · machine · 264 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_esp32_thing_esp32_thing_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B38) | GPIO and crystal | 32K_XN and 32K_XP also meet Y2. Check loading and CHIP_PU. VUSB-RAW and V_BATT are distinct. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B39) | GPIO and serial | U0RXD and U0TXD share U4. Check boot straps and the raw USB and battery rails. |
<!-- catalogue-blocks:end -->
