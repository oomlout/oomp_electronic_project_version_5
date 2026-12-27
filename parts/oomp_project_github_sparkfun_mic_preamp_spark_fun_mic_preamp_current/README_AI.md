<!-- oomp:reference:start -->
# Spark Fun Mic Preamp

[Definition](../../config/part_details/oomp_project_github_sparkfun_mic_preamp_spark_fun_mic_preamp_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_mic_preamp_spark_fun_mic_preamp_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `487cc83c011b47f3fd74ce0c9dd4ddde391909077760d8e69ee7d034b9d145c2`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_sparkfun` · proposed · machine · 37 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mic_preamp_spark_fun_mic_preamp_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | Dynamic mic input | DYNAMIC_+ couples to Q1 base via C5. Pin 1 is GND. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B6) | Electret mic input | ELECTRET_+ takes bias from R3 and couples through C2 and C1 to Q1 base. Pin 1 is GND. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B7) | Switched preamp power | VCC reaches S1 before LED1 and R1. GND reaches Q1 emitter. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B8) | Preamp output | OUTPUT_+ couples via C3 from Q1 collector. The same net reaches J1 PWR. |
<!-- catalogue-blocks:end -->
