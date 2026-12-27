<!-- oomp:reference:start -->
# Adafruit Qualia S3 RGB666

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_qualia_s3_rgb666_pcb_adafruit_qualia_s3_rgb666_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_qualia_s3_rgb666_pcb_adafruit_qualia_s3_rgb666_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `adb70bf26ee30289675747be69d965ed65c5897f54189c74ab6a911355046e99`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_parallel_adafruit` · proposed · machine · 274 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_qualia_s3_rgb666_pcb_adafruit_qualia_s3_rgb666_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B31) | Peripheral SPI | CS, MISO, MOSI and SCK reach U3 alongside A0, A1, reset, boot and TXD0 alone. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B32) | Double tap | DBLTAP contact at the controller. |
<!-- catalogue-blocks:end -->
