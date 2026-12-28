<!-- atlas-category:start -->
# Local bypass capacitor · buspirate5_hardware

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0594 · a452a8

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_dangerousprototypes_buspirate5_hardware_5_rev10a/README.md) · [Board pattern](../../../board_pattern_interface_bus_analyzer/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_dangerousprototypes_buspirate5_hardware_5_rev10a/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C107 | 2.2uF | 1 → +1V1, 2 → GND | Recorded association with U103 at DVDD on +1V1 | [B5](../../../functional_block_controller_microcontroller_rp2040/example/example_0018/README.md) |
| C117 | 0.1uF | 1 → +1V1, 2 → GND | Recorded association with U103 at DVDD on +1V1 | [B5](../../../functional_block_controller_microcontroller_rp2040/example/example_0018/README.md) |
| C103 | 0.1uF | 1 → +3V3, 2 → GND | Inferred association with U102 at VCC on +3V3 | [B154](../../../functional_block_memory_flash/example/example_0036/README.md) |
| C104 | 2.2uF | 1 → +3V3, 2 → GND | Inferred association with U102 at VCC on +3V3 | [B154](../../../functional_block_memory_flash/example/example_0036/README.md) |
| C121 | 0.1uF | 1 → +3V3, 2 → GND | Inferred association with U105 at VCC on +3V3 | [B153](../../../functional_block_memory_flash/example/example_0035/README.md) |
| C301 | 0.1uF | 1 → GND, 2 → +3V3 | Inferred association with U301 at VCCA on +3V3 | [B142](../../../functional_block_level_translation_integrated_74lvc1/example/example_0004/README.md) |
| C302 | 0.1uF | 1 → GND, 2 → +3V3 | Inferred association with U302 at VCCA on +3V3 | [B143](../../../functional_block_level_translation_integrated_74lvc1/example/example_0005/README.md) |
| C303 | 0.1uF | 1 → GND, 2 → +3V3 | Inferred association with U303 at VCCA on +3V3 | [B144](../../../functional_block_level_translation_integrated_74lvc1/example/example_0006/README.md) |
| C307 | 0.1uF | 1 → GND, 2 → +3V3 | Inferred association with U304 at VCCA on +3V3 | [B145](../../../functional_block_level_translation_integrated_74lvc1/example/example_0007/README.md) |
| C308 | 0.1uF | 1 → GND, 2 → +3V3 | Inferred association with U305 at VCCA on +3V3 | [B146](../../../functional_block_level_translation_integrated_74lvc1/example/example_0008/README.md) |
| C309 | 0.1uF | 1 → GND, 2 → +3V3 | Inferred association with U306 at VCCA on +3V3 | [B147](../../../functional_block_level_translation_integrated_74lvc1/example/example_0009/README.md) |
| C313 | 0.1uF | 1 → GND, 2 → +3V3 | Inferred association with U307 at VCCA on +3V3 | [B148](../../../functional_block_level_translation_integrated_74lvc1/example/example_0010/README.md) |
| C314 | 0.1uF | 1 → GND, 2 → +3V3 | Inferred association with U308 at VCCA on +3V3 | [B149](../../../functional_block_level_translation_integrated_74lvc1/example/example_0011/README.md) |
| C501 | 0.1uF | 1 → GND, 2 → +3V3 | Inferred association with U501 at VCC on +3V3 | [B151](../../../functional_block_logic_shift_register/example/example_0004/README.md) |
| C502 | 0.1uF | 1 → GND, 2 → +3V3 | Inferred association with U502 at VCC on +3V3 | [B152](../../../functional_block_logic_shift_register/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
