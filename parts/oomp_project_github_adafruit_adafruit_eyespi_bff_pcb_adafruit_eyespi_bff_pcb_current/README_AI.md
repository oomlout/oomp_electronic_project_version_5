<!-- oomp:reference:start -->
# Adafruit EYESPI BFF PCB

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_eyespi_bff_pcb_adafruit_eyespi_bff_pcb_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_eyespi_bff_pcb_adafruit_eyespi_bff_pcb_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `91e1eb71244bcbd69a6bb31b7c6e880736642adbb76f5d447ba02f43eb749587`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_passive_adapter_display_adafruit` · proposed · machine · 68 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_eyespi_bff_pcb_adafruit_eyespi_bff_pcb_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP10](oomp_normalized/presentation/functional_blocks.html#B10) | RESET access | RESET reaches X1. Only peer is X1 reset. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | INT access | INT reaches X1. Optional link via SJ6 to A0. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B12) | TS_CS access | TS_CS reaches X1. Optional link via SJ5 to A1. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B13) | MEM_CS access | MEM_CS reaches X1. Optional link via SJ4 to A2. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B14) | SD_CS access | SD_CS reaches X1. Optional link via SJ3 to A3. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B15) | TFT_CS access | TFT_CS reaches X1. Optional link via SJ2 to TX. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B16) | TFT_DC access | TFT_DC reaches X1. Optional link via SJ1 to RX. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B17) | LITE access | LITE reaches X1. Only peer is X1 BACKLITE. |
<!-- catalogue-blocks:end -->
