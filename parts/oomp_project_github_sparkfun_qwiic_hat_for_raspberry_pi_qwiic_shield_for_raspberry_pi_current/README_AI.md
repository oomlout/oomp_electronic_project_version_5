<!-- oomp:reference:start -->
# Qwiic Shield for Raspberry Pi

[Definition](../../config/part_details/oomp_project_github_sparkfun_qwiic_hat_for_raspberry_pi_qwiic_shield_for_raspberry_pi_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_qwiic_hat_for_raspberry_pi_qwiic_shield_for_raspberry_pi_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `2cf248a70462c7c801bc9dddfe045bb3aee466e2c24fc08e685b62d4b2060b6a`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_interface_shield_i2c_sparkfun` · proposed · machine · 83 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_hat_for_raspberry_pi_qwiic_shield_for_raspberry_pi_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J12](oomp_normalized/presentation/functional_blocks.html#B1) | I²C access | SCL and SDA reach the Pi. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B3) | Serial access | RX and TX reach the Pi. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B4) | SPI and control | CS, MISO, MOSI and SCK reach the Pi. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B5) | Power rails | Shared contacts on 3.3V, 5V, GND. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B6) | Digital I/O | D6, D7, D12, D16, D20 and D21 reach U3. |
| [U3](oomp_normalized/presentation/functional_blocks.html#B7) | Pi peripheral I/O | SCL, SDA, SPI, RX, TX and GPIO reach the shield. ID_SCL and ID_SDA have no peers. |
<!-- catalogue-blocks:end -->
