<!-- oomp:reference:start -->
# Spark Fun Pi AVR Programmer HAT

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_pi_avr_programmer_hat_spark_fun_pi_avr_programmer_hat_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_pi_avr_programmer_hat_spark_fun_pi_avr_programmer_hat_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `18cb1f3ee297ea82496fb437c560865e0552b0163aa0e125c1c7b736df69d14e`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_programmer_isp_sparkfun` · proposed · machine · 167 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_pi_avr_programmer_hat_spark_fun_pi_avr_programmer_hat_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B22) | AVR target | BRD_MOSI, BRD_MISO, BRD_SCK and BRD_RST reach U2. Check VCC_T. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B23) | Pi programmer control | SCK, MOSI, MISO, RST and PGM_CTRL serve programming. RXI and TXO have no other endpoint. |
<!-- catalogue-blocks:end -->
