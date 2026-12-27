<!-- oomp:reference:start -->
# Adafruit TSC2007

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_tsc2007_pcb_adafruit_tsc2007_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_tsc2007_pcb_adafruit_tsc2007_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `7230f95c29fe4d7cbc2019394d0b954314398e73a0030e5d77958e4233fef88d`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_touch_controller_i2c_adafruit` · proposed · machine · 83 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_tsc2007_pcb_adafruit_tsc2007_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B1) | I²C and control | Q2 translates SCL/SDA. INT reaches IC1 and SJ4. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B11) | Panel contacts | JP4 carries X+ and Y+. JP5 carries X− and Y− to IC1. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B12) | Panel contacts | JP4 carries X+ and Y+. JP5 carries X− and Y− to IC1. |
<!-- catalogue-blocks:end -->
