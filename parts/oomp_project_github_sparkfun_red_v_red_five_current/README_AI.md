<!-- oomp:reference:start -->
# Red Five

[Definition](../../config/part_details/oomp_project_github_sparkfun_red_v_red_five_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_red_v_red_five_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `7812920877aa19e121d9676785a08945af2d4f092333150d782f2499f68a6aba`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_sparkfun` · proposed · machine · 363 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_red_v_red_five_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP13](oomp_normalized/presentation/functional_blocks.html#B5) | GPIO and I2C | IO9-11 and SCL/SDA connect to U4. Pin 1 and the extra isolated PCB lands have no assigned signal. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | SPI and I2C | Paired lands for FE310 IO0-2, SCL/SDA, SPI clock and data and ground. Both position 3 lands are unassigned. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B29) | Power and wake | Paired VIN, 3.3V, 5V, reset, wake and return contacts reach supply stages and FE310. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B30) | FE310 JTAG | TCK, TDI, TDO, TMS and reset reach the FE310 and U6 with 3.3V and ground. One unused contact. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B31) | GPIO and serial | Paired contacts expose FE310 IO18-23 and RXI/TXO shared with U6. |
<!-- catalogue-blocks:end -->
