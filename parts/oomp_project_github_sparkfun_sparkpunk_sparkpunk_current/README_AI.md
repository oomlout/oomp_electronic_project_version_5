<!-- oomp:reference:start -->
# sparkpunk

[Definition](../../config/part_details/oomp_project_github_sparkfun_sparkpunk_sparkpunk_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_sparkpunk_sparkpunk_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `be13bed67aef5fc80f924f358cd6cace1a51b11d6fd790e5fd1f697e18d7b764`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_audio_sparkfun` · proposed · machine · 168 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_sparkpunk_sparkpunk_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP7](oomp_normalized/presentation/functional_blocks.html#B12) | Timer 1 capacitor | VCAP1 joins C3 to IC1 THR and TRIG. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B13) | Timer 1 control | VCC2 is IC1 CV with C1 to ground. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B14) | Timer 2 control | VCC1 is IC1 CV2 with C2 to ground. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B15) | External gate | D2 anode reaches the common reset path through D2. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B16) | Battery return | Both contacts reach battery negative and circuit ground. |
| [JP17](oomp_normalized/presentation/functional_blocks.html#B17) | Battery return | Both contacts reach battery negative and circuit ground. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B18) | Mixer input | C6 and R6 couple this input to IC3A minus. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B19) | Timer 1 output | POT1 reaches IC1 OUT and RV1 wiper. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B20) | Timer 1 resistance | RV1 end A reaches VCAP1 through R3. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B21) | Timer 2 output | POT2 reaches IC1 OUT2 and RV2 wiper. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B22) | Timer 2 resistance | RV2 end A reaches THR2 and TRIG2 through R4. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B23) | Filter feedback | IC3B minus reaches C11 and RV3. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B24) | Filter capacitor node | Both pads share the RV3A net with C12 and C13. RV3A endpoints and wiper share the same node. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B25) | Filter capacitor node | Both pads share the RV3A net with C12 and C13. RV3A endpoints and wiper share the same node. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B26) | Filter output | FILT-OUT reaches IC3B output and RV4. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B27) | Jack switch | SPK reaches tip switch TSH. Plug state unknown. |
| [JP16](oomp_normalized/presentation/functional_blocks.html#B28) | Switched supply | VCC after S6 and D3 supplies the ICs. |
<!-- catalogue-blocks:end -->
