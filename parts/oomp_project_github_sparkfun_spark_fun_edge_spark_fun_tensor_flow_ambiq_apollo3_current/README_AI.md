<!-- oomp:reference:start -->
# Spark Fun Tensor Flow Ambiq Apollo3

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_edge_spark_fun_tensor_flow_ambiq_apollo3_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_edge_spark_fun_tensor_flow_ambiq_apollo3_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `6f7519050335d856cf82dab030a10e4d82f195eaca5b407104a891462f1f11ee`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_controller_machine_learning_sparkfun` · proposed · machine · 228 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_edge_spark_fun_tensor_flow_ambiq_apollo3_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B26) | Serial target | UART-RX and UART-TX reach U5 alongside DTR. Check FTDI_VCC through D2. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B27) | Return row | Five ground contacts provide returns for external signals on J3. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B28) | Artemis access | A16, A31, 44 and 45 reach U5 alongside VDD. Check returns at J1. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B29) | SWD debug | SWDCK, SWDIO, AD33/SWO and reset reach U5 with VDD and ground. |
<!-- catalogue-blocks:end -->
