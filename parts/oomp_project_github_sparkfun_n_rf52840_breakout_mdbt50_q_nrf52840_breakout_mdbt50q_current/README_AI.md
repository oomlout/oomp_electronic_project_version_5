<!-- oomp:reference:start -->
# nrf52840 breakout mdbt50q

[Definition](../../config/part_details/oomp_project_github_sparkfun_n_rf52840_breakout_mdbt50_q_nrf52840_breakout_mdbt50q_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_n_rf52840_breakout_mdbt50_q_nrf52840_breakout_mdbt50q_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `bd5d8fe08df4d0ce53313c1f3905dc5ba966c061eb9e7ca64e5b191c4f7ba2ef`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_bluetooth_sparkfun` · proposed · machine · 209 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_n_rf52840_breakout_mdbt50_q_nrf52840_breakout_mdbt50q_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J12](oomp_normalized/presentation/functional_blocks.html#B17) | Battery access | Access the battery connections · Exposes GND, V_BATT |
| [J14](oomp_normalized/presentation/functional_blocks.html#B18) | Ground access | Connect the common return · Exposes GND |
| [J5](oomp_normalized/presentation/functional_blocks.html#B19) | Digital I/O | Connect external digital inputs or outputs · Exposes P0.15, P0.17 · connects to U1 MDBT50Q |
| [J7](oomp_normalized/presentation/functional_blocks.html#B20) | Digital I/O | Connect external digital inputs or outputs · Exposes P0.09/NFC1, P0.10/NFC2, P0.19, P0.20, P0.21, P0.22, P0.23 · connects to U1 MDBT50Q |
| [J9](oomp_normalized/presentation/functional_blocks.html#B21) | Ground access | Connect the common return · Exposes GND |
| [J13](oomp_normalized/presentation/functional_blocks.html#B22) | Ground access | Connect the common return · Exposes GND |
| [J2](oomp_normalized/presentation/functional_blocks.html#B23) | Analog signals + Digital I/O | Exposes 3.3V, GND, P0.02/AIN0, P0.03/AIN1, P0.04/AIN2, P0.05/AIN3, P0.28/AIN4 and more · connects to U1 MDBT50Q / J8 CORTEX_DEBUG_PTH |
| [J4](oomp_normalized/presentation/functional_blocks.html#B32) | SWD debug | Connect a debugger to clock and data · Exposes SWDCLK, SWDIO · connects to J8 CORTEX_DEBUG_PTH / U1 MDBT50Q |
<!-- catalogue-blocks:end -->
