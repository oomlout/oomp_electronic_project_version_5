<!-- oomp:reference:start -->
# Adafruit 40pin TFT friend

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_40_pin_tft_friend_adafruit_40pin_tft_friend_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_40_pin_tft_friend_adafruit_40pin_tft_friend_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `d1e200b3d827691dd11b62da4069d667b73505c9bdea792d3b67f5b6a1117b0c`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_display_adapter_parallel_adafruit` · proposed · machine · 124 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_40_pin_tft_friend_adafruit_40pin_tft_friend_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [TOUCH0](oomp_normalized/presentation/functional_blocks.html#B5) | Touch electrodes | XL, XR, YD and YU reach J1 directly. |
| [CONTROL0](oomp_normalized/presentation/functional_blocks.html#B6) | RGB timing | DE, HSYNC, VSYNC and ON/OFF reach J1 directly. Pin 5 reaches CLK through R5. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | Panel and backlight power | VIN feeds U2 and U3. PWM controls U3. +3V3, +24V, LEDK and GND also reach this row. |
| [BLUE0](oomp_normalized/presentation/functional_blocks.html#B8) | Blue data | B0 to B7 connect directly to the eight blue contacts of J1. |
| [GREEN0](oomp_normalized/presentation/functional_blocks.html#B9) | Green data | G0 to G7 connect directly to the eight green contacts of J1. |
| [RED0](oomp_normalized/presentation/functional_blocks.html#B10) | Red data | R0 to R7 connect directly to the eight red contacts of J1. |
<!-- catalogue-blocks:end -->
