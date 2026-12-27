<!-- oomp:reference:start -->
# Weather Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_weather_shield_weather_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_weather_shield_weather_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `7ad7c456ca1bc1c8f21dbb5961199eba8e58ebc0adb8680f06386a87096f702c`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_shield_i2c_sparkfun` · proposed · machine · 150 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_weather_shield_weather_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U1](oomp_normalized/presentation/functional_blocks.html#B21) | Arduino weather sensors | HV_SCL, HV_SDA and serial pairs accompany light, wind, rain and battery sensing. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B23) | Backup rail | V_BATT and ground share the backup contacts. |
<!-- catalogue-blocks:end -->
