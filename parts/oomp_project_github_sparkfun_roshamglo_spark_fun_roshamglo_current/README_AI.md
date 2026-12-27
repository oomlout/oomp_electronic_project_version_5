<!-- oomp:reference:start -->
# Spark Fun Roshamglo

[Definition](../../config/part_details/oomp_project_github_sparkfun_roshamglo_spark_fun_roshamglo_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_roshamglo_spark_fun_roshamglo_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `322a21ac72a54f6270c6a00da7739bee4371d04789d84875c97ab7e9360296e7`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_game_controller_infrared_sparkfun` · proposed · machine · 108 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_roshamglo_spark_fun_roshamglo_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B17) | Joystick and IR pins | GPIO 0 to 2 reach the joystick. GPIO 3 reaches the IR receiver link. VIN and 3.3V are also exposed. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B18) | Control and status | Use the control or status pins · Exposes 4, 5, 6, 7, 8, GND, ~{RESET} · connects to IC1 ATTINY84A / S1 JOYSTICK_MINI |
| [J1](oomp_normalized/presentation/functional_blocks.html#B19) | IR LED resistor contacts | The two contacts span R6 from 3.3V to the D6 anode. |
<!-- catalogue-blocks:end -->
