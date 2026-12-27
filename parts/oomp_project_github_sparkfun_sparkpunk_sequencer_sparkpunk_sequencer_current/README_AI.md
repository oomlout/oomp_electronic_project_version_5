<!-- oomp:reference:start -->
# sparkpunk sequencer

[Definition](../../config/part_details/oomp_project_github_sparkfun_sparkpunk_sequencer_sparkpunk_sequencer_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_sparkpunk_sequencer_sparkpunk_sequencer_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `895992b0165a554717168a54dca132e7c9d4e458400924c59099148b736401b5`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_sequencer_sparkfun` · proposed · machine · 372 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_sparkpunk_sequencer_sparkpunk_sequencer_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP5](oomp_normalized/presentation/functional_blocks.html#B92) | Control voltage | IC3B feedback and output node. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B93) | CV1 | IC2A output through R10. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B94) | CV2 | IC2A output through R26. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B95) | Gate | IC2B output through R15. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B96) | Return | Ground shared by BAT1 and the analog and logic stages. |
| [JP100](oomp_normalized/presentation/functional_blocks.html#B97) | First step | STEP1 connects to the first IC6 output. |
| [JP1000](oomp_normalized/presentation/functional_blocks.html#B98) | Step 10 | STEP10 and LASTSTEP are separate contacts. A link can feed this count to the one-shot path via SJ5. |
| [JP200](oomp_normalized/presentation/functional_blocks.html#B99) | Step 2 | STEP2 and LASTSTEP are separate contacts. A link can feed this count to the one-shot path via SJ5. |
| [JP300](oomp_normalized/presentation/functional_blocks.html#B100) | Step 3 | STEP3 and LASTSTEP are separate contacts. A link can feed this count to the one-shot path via SJ5. |
| [JP400](oomp_normalized/presentation/functional_blocks.html#B101) | Step 4 | STEP4 and LASTSTEP are separate contacts. A link can feed this count to the one-shot path via SJ5. |
| [JP500](oomp_normalized/presentation/functional_blocks.html#B102) | Step 5 | STEP5 and LASTSTEP are separate contacts. A link can feed this count to the one-shot path via SJ5. |
| [JP600](oomp_normalized/presentation/functional_blocks.html#B103) | Step 6 | STEP6 and LASTSTEP are separate contacts. A link can feed this count to the one-shot path via SJ5. |
| [JP700](oomp_normalized/presentation/functional_blocks.html#B104) | Step 7 | STEP7 and LASTSTEP are separate contacts. A link can feed this count to the one-shot path via SJ5. |
| [JP800](oomp_normalized/presentation/functional_blocks.html#B105) | Step 8 | STEP8 and LASTSTEP are separate contacts. A link can feed this count to the one-shot path via SJ5. |
| [JP900](oomp_normalized/presentation/functional_blocks.html#B106) | Step 9 | STEP9 and LASTSTEP are separate contacts. A link can feed this count to the one-shot path via SJ5. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B107) | Tempo control | IC1 control input changes the timer threshold. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B108) | Supply | VCC shared by the timer, logic and amplifiers. |
<!-- catalogue-blocks:end -->
