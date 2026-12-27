<!-- oomp:reference:start -->
# Spark Fun Artemis Global Tracker

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_artemis_global_tracker_spark_fun_artemis_global_tracker_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_artemis_global_tracker_spark_fun_artemis_global_tracker_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `cf6849d9899f9dee0857e74d5c43fa532b0507a25f5a31b036d6ce2870db3e70`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_gnss_tracker_sparkfun` · proposed · machine · 458 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_artemis_global_tracker_spark_fun_artemis_global_tracker_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [!RESET0](oomp_normalized/presentation/functional_blocks.html#B76) | Reset tap | Reset reaches U7 and the debug row. |
| [EN0](oomp_normalized/presentation/functional_blocks.html#B77) | Regulator enable | The EN contact reaches U10. Check the nearby 3V3EN link. |
| [GND0](oomp_normalized/presentation/functional_blocks.html#B78) | Common return | GND joins the Artemis supply and regulator returns. |
| [J13](oomp_normalized/presentation/functional_blocks.html#B79) | D37 access | Single D37 contact to U7. Supply and ground are separate. |
| [SC1+0](oomp_normalized/presentation/functional_blocks.html#B80) | Upper capacitor | The upper positive terminal reaches LTC3225_VOUT and U3. |
| [SC1-0](oomp_normalized/presentation/functional_blocks.html#B81) | Capacitor midpoint | Both terminals reach U2 CX between the two capacitor positions. |
| [SC2+0](oomp_normalized/presentation/functional_blocks.html#B82) | Capacitor midpoint | Both terminals reach U2 CX between the two capacitor positions. |
| [SC2-0](oomp_normalized/presentation/functional_blocks.html#B83) | Lower capacitor | This negative terminal joins U2 ground. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B84) | Input link | The two pads expose VBUS and VIN. Check fitted link and sources before joining. |
| [J10](oomp_normalized/presentation/functional_blocks.html#B85) | Artemis I/O | AD31, AD32, D42 and D43 reach U7 on this no-pop row. |
| [J11](oomp_normalized/presentation/functional_blocks.html#B86) | Artemis I/O | AD11, AD12, AD29 and D15 reach U7 on this no-pop row. |
| [SPI0](oomp_normalized/presentation/functional_blocks.html#B87) | Artemis SPI | D5 SCK, D6 MISO and D7 MOSI reach U7 alongside D4, D35 and the 3.3V supply. |
| [I2C0](oomp_normalized/presentation/functional_blocks.html#B88) | GNSS bus | D8 SCL and D9 SDA join U4. This is separate from Qwiic on D39 and D40. |
| [DEBUG0](oomp_normalized/presentation/functional_blocks.html#B89) | SWD debug | SWDCK, SWDIO, D33 and reset join Artemis U7. Check 3.3V before connecting. |
<!-- catalogue-blocks:end -->
