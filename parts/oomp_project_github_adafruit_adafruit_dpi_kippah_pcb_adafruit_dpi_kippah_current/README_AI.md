<!-- oomp:reference:start -->
# Adafruit DPI Kippah

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_dpi_kippah_pcb_adafruit_dpi_kippah_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_dpi_kippah_pcb_adafruit_dpi_kippah_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b87730c982e42b96a580a86181e6ea9cf461932e8c47dbe727df98a919a1d98d`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_parallel_adafruit` · partial · machine · 234 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

U3 FAN5333BSX on FAN5331 device requires confirmation before relying on the backlight circuit.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_dpi_kippah_pcb_adafruit_dpi_kippah_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B24) | Pi host | R2 to R7, G2 to G7 and B2 to B7 share the display path with CLK, DE, HSYNC and VSYNC. |
<!-- catalogue-blocks:end -->
