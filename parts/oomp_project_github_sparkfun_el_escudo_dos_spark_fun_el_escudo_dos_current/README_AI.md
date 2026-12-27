<!-- oomp:reference:start -->
# Spark Fun EL Escudo Dos

[Definition](../../config/part_details/oomp_project_github_sparkfun_el_escudo_dos_spark_fun_el_escudo_dos_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_el_escudo_dos_spark_fun_el_escudo_dos_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `694f9575f7a8a424ad6f6f7687a152db313f6dbecb2d028787d6df0782deeb6d`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_host_shield_arduino_el_sparkfun` · proposed · machine · 209 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_el_escudo_dos_spark_fun_el_escudo_dos_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B16) | EL channel A | The pair repeats CHAN_A0 between U2 T1 and HVGND. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B17) | Inverter supply | INV and logic ground repeat JP11. SJ1 provides a link to RAW. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B18) | Inverter HV contacts | HV and HVGND repeat JP14 on the switched load side. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B19) | EL channel B | The pair repeats CHAN_B0 between U4 T1 and HVGND. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B20) | EL channel C | The pair repeats CHAN_C0 between U6 T1 and HVGND. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B21) | EL channel D | The pair repeats CHAN_D0 between U8 T1 and HVGND. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B22) | EL channel E | The pair repeats CHAN_E0 between U10 T1 and HVGND. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B23) | EL channel F | The pair repeats CHAN_F0 between U12 T1 and HVGND. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B24) | EL channel G | The pair repeats CHAN_G0 between U14 T1 and HVGND. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B25) | EL channel H | The pair repeats CHAN_H0 between U16 T1 and HVGND. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B26) | EL channel controls | EL_A through EL_H reach eight separate optocoupler inputs from the Arduino shield. |
<!-- catalogue-blocks:end -->
