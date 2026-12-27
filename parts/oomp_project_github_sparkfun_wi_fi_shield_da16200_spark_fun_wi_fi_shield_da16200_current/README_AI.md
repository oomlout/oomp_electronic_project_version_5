<!-- oomp:reference:start -->
# Spark Fun Wi Fi Shield DA16200

[Definition](../../config/part_details/oomp_project_github_sparkfun_wi_fi_shield_da16200_spark_fun_wi_fi_shield_da16200_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_wi_fi_shield_da16200_spark_fun_wi_fi_shield_da16200_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `f1e38c376cc7a7afaed1e11f6552bfe0c219c2a9dde1c0a1290984f3e21bf672`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_shield_wifi_sparkfun` · proposed · machine · 163 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_wi_fi_shield_da16200_spark_fun_wi_fi_shield_da16200_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B17) | Serial access | 3.3V to MEAS0. GND to U1. U0RXI to U1. U0TXO to U1. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B18) | GPIO access | HDR_GPIOA0 to HDR_GPIOA3 are selectable GPIO. Verify links to U1. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B19) | GPIO and wake | HDR_GPIOA6/A10 and GPIOC6 to GPIOC8 accompany HDR_RTC_WAKE2. Check jumper routing. |
| [B1](oomp_normalized/presentation/functional_blocks.html#B20) | Arduino host | ARD_SCL and ARD_SDA reach U1. SPI_CIPO, COPI, SCK and CS share routing options. Check hardware or software UART. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B21) | Debug pair | Only TCLK and TMS reach U1 alongside 3.3V and GND. A full JTAG chain is not established. |
<!-- catalogue-blocks:end -->
