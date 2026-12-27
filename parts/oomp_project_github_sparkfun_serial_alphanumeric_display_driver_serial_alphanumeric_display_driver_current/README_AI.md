<!-- oomp:reference:start -->
# Serial Alphanumeric Display Driver

[Definition](../../config/part_details/oomp_project_github_sparkfun_serial_alphanumeric_display_driver_serial_alphanumeric_display_driver_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_serial_alphanumeric_display_driver_serial_alphanumeric_display_driver_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `e275fa0568e11fec0c39fd63f463cea2e4af449f4689091e5f7d91f0936c0b92`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_breakout_sparkfun` · partial · machine · 70 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | Binary Eagle pair prevents independent verification of original signal and gate assignments. Recover XML or an independent native export.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_serial_alphanumeric_display_driver_serial_alphanumeric_display_driver_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [OUTPUT0](oomp_normalized/presentation/functional_blocks.html#B4) | Display chain output | SDO reaches U3. CLK, LE, OE, VCC and GND are shared with the other header. Converted evidence only. |
| [INPUT0](oomp_normalized/presentation/functional_blocks.html#B5) | Display chain input | SDI reaches U3. CLK, LE, OE, VCC and GND are shared with the other header. Converted evidence only. |
<!-- catalogue-blocks:end -->
