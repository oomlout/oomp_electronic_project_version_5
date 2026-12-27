<!-- oomp:reference:start -->
# Artemis Dev Kit

[Definition](../../config/part_details/oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `83d74129f4fb3535940e4cee56202a0bd933799e3a0a15bc22b9bd28f0113715`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_artemis_sparkfun` · proposed · machine · 434 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J12](oomp_normalized/presentation/functional_blocks.html#B29) | Rail access | Separate 1.8V, 3.3V and V_USB contacts plus GND. Verify source choice. |
| [J23](oomp_normalized/presentation/functional_blocks.html#B30) | Ground access | GND to U1. |
| [J24](oomp_normalized/presentation/functional_blocks.html#B31) | Ground access | GND to U1. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B32) | Rail access | Separate 1.8V, 3.3V and V_USB contacts plus GND. Verify source choice. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B33) | Rail access | Separate 1.8V, 3.3V and V_USB contacts plus GND. Verify source choice. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B34) | Artemis I/O | D16, D31 and D36 to D45 are replicated on three rows. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B35) | Artemis I/O | D13, D23_LED, D24 to D29 and D32 to D35 are replicated on three rows. |
| [J14](oomp_normalized/presentation/functional_blocks.html#B36) | Artemis I/O | D13, D23_LED, D24 to D29 and D32 to D35 are replicated on three rows. |
| [J22](oomp_normalized/presentation/functional_blocks.html#B37) | Artemis I/O | D16, D31 and D36 to D45 are replicated on three rows. |
| [J25](oomp_normalized/presentation/functional_blocks.html#B38) | Artemis I/O | D13, D23_LED, D24 to D29 and D32 to D35 are replicated on three rows. |
| [J26](oomp_normalized/presentation/functional_blocks.html#B39) | Artemis I/O | D16, D31 and D36 to D45 are replicated on three rows. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B40) | SWD debug | Target SWCLK, SWDIO, SWO and reset reach Artemis. Check loading by the interface. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B41) | SWD debug | Interface SWDCLK, SWDIO and reset reach DAPLink. NC5 and NC6 labels alone do not establish connectivity. |
<!-- catalogue-blocks:end -->
