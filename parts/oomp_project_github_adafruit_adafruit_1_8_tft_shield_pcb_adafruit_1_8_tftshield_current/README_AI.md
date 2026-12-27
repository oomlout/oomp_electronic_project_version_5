<!-- oomp:reference:start -->
# Adafruit 1.8 TFTshield

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_1_8_tft_shield_pcb_adafruit_1_8_tftshield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_1_8_tft_shield_pcb_adafruit_1_8_tftshield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `c45fd43e6d503c6a6228ffa5c2d87a2a14fd5360705193e9899581e60651fe93`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_shield_spi_adafruit` · proposed · machine · 141 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_1_8_tft_shield_pcb_adafruit_1_8_tftshield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U$2](oomp_normalized/presentation/functional_blocks.html#B5) | Arduino display and card SPI | Shared clock and data accompany independent CARDCS_5V and TFTCS_5V selects. |
| [BACKLITE0](oomp_normalized/presentation/functional_blocks.html#B6) | Backlight control | R9 biases the R2 path to Q1. |
| [NAV0](oomp_normalized/presentation/functional_blocks.html#B7) | Navigation sense | NAV0 and ANALOGS0 pin 3 meet the BTN1 resistor ladder. |
| [ANALOGS0](oomp_normalized/presentation/functional_blocks.html#B8) | Navigation sense | NAV0 and ANALOGS0 pin 3 meet the BTN1 resistor ladder. |
| [POWER0](oomp_normalized/presentation/functional_blocks.html#B9) | Host power and reset | +5V feeds IC2. RESET_5V reaches the switch and buffer. |
| [DIGITALS0](oomp_normalized/presentation/functional_blocks.html#B10) | Digital and card select | CARDCS_5V reaches IC1 alongside the host digital contacts. |
| [DIGITALS2](oomp_normalized/presentation/functional_blocks.html#B11) | Display and card SPI | Clock and MOSI reach IC1. MISO returns from the card. TFTCS_5V and TFTDC_5V control the panel. |
<!-- catalogue-blocks:end -->
