<!-- oomp:reference:start -->
# OBD II UART

[Definition](../../config/part_details/oomp_project_github_sparkfun_obd_ii_uart_obd_ii_uart_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_obd_ii_uart_obd_ii_uart_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `1d11f40516c7ca6858e343a33152b214db4799110d9500066ab8671c28392a20`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_interface_obd_sparkfun` · proposed · machine · 233 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_obd_ii_uart_obd_ii_uart_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP9](oomp_normalized/presentation/functional_blocks.html#B58) | NVM reset | DNP contacts expose RST_NVM and ground. Check IC1 and the R5 indicator branch. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B59) | Vehicle bus access | CAN_HI and CAN_LO share IC4 and X2. J1850 and K/L lines also join X2. Check VBAT downstream of D4. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B60) | Host serial | DNP row. RX-I and TX-O reach IC1. TX-O has a 5V pull-up at R25. NC1 to NC3 do not establish serial controls. |
<!-- catalogue-blocks:end -->
