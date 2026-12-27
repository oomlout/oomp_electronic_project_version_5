<!-- oomp:reference:start -->
# mp3 trigger

[Definition](../../config/part_details/oomp_project_github_sparkfun_mp3_trigger_mp3_trigger_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_mp3_trigger_mp3_trigger_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `5511ca0f19fca6ceaedf217759c8f1011ecbb18825e2e8243f404710519d421c`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_sparkfun` · proposed · machine · 316 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mp3_trigger_mp3_trigger_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B37) | Serial triggers | TX and RX-I reach U1 with R20 on RX. USBVCC goes to S2. Check SJ1 and switch position. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B38) | ISSP access | XRES, TRIG17 and TRIG18 meet U1 for labelled ISSP access with VBUS and ground. |
| [U10](oomp_normalized/presentation/functional_blocks.html#B39) | Trigger inputs | T1-16 reach U3 through 100 ohm legs. T17/18 reach U1 and JP9 via R37/38. |
| [U9](oomp_normalized/presentation/functional_blocks.html#B40) | Trigger returns | All 18 positions share ground for the U10 trigger bank. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B41) | VBUS test | VBUS and ground expose the S2 rail before F1. |
<!-- catalogue-blocks:end -->
