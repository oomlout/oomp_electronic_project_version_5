<!-- oomp:reference:start -->
# USB-C Power Delivery Adapter

[Definition](../../config/part_details/oomp_project_github_antmicro_usb_c_power_adapter_usb_c_power_adapter_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_antmicro_usb_c_power_adapter_usb_c_power_adapter_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `f2ca55189e62f4f2638b7bde1058085ea6ab8bce9f7d846ca6946c1174d9c0e3`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_power_converter_usb_pd` · proposed · proposal · 334 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Check the selected PD profile, FB2 stuffing and regulator options before energizing. FB2 lies between VCC and +12V in the source. The CAD does not verify actual fitted options.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_antmicro_usb_c_power_adapter_usb_c_power_adapter_current/functional_blocks.html
<!-- catalogue-blocks:end -->
