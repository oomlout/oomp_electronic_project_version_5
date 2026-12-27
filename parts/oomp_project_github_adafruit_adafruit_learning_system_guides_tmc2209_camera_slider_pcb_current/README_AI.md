<!-- oomp:reference:start -->
# TMC2209 Camera Slider PCB

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_learning_system_guides_tmc2209_camera_slider_pcb_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_learning_system_guides_tmc2209_camera_slider_pcb_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `71fe6d308904a787533939dbf5cb74d4f3a67e482504e0c6265d8e88295c8e3b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_driver_adafruit` · proposed · machine · 83 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_learning_system_guides_tmc2209_camera_slider_pcb_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MOTOR1](oomp_normalized/presentation/functional_blocks.html#B3) | Motor module serial | Pin 2 shares RX with KB2040-1 and reaches TX via 2.2k R1. EN_1 has no peer. Pins 3–8 open. |
| [MOTOR2](oomp_normalized/presentation/functional_blocks.html#B4) | Motor module serial | Pin 2 shares RX_2 with KB2040-1 and reaches TX_2 via 2.2k R2. EN_2 has no peer. Pins 3–8 open. |
| [TFT0](oomp_normalized/presentation/functional_blocks.html#B5) | TFT serial and control | MO, SCK and CS reach KB2040-2. DC and RST reach KB2040-1. LIT has no peer. Pin 11 is +3V3. |
| [KB2040-1](oomp_normalized/presentation/functional_blocks.html#B6) | Encoder and motor serial | ENC_A, ENC_B and button reach ROTARY0. Two TX/RX pairs join via R1 and R2. DC and RST reach TFT0. |
| [KB2040-2](oomp_normalized/presentation/functional_blocks.html#B7) | Display and auxiliary I/O | CS, MO and SCK reach TFT0. A2/A3 reach X2/X1. D- has no peer. +5V and +3V3 are separate. |
| [MPM3601](oomp_normalized/presentation/functional_blocks.html#B8) | Regulator module | VCC reaches the barrel and J1/J2. +5V reaches KB2040-2. MPM_EN has no peer. |
<!-- catalogue-blocks:end -->
