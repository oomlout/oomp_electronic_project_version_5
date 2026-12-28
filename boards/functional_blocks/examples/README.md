# Functional blocks and examples

Only technical functions are top-level functional parts. For example, the voltage-specific AP2112K branch and the broader AP2112K branch keep separate identities. A manufacturer or product line describes where a design came from. It no longer creates a part.

[Browse functional blocks](../../../parts/functional_block/README.md) · [Example numbers](../../../config/functional_blocks/example_numbers.json) · [Component role proposals](../../../report/functional_blocks/proposals/component_roles/starter_roles.yaml)

## Finding a design

1. Follow a function into `parts/<functional_block_id>/example/README.md`. Large example lists are paged in groups of 200.
2. Open a numbered folder such as `example_0001`. The number is permanent within that parent. The record carries its former ID, original maker and source, and every associated board, reference list, block and placement signature.
3. Single placements appear directly in the example record. Multiple placements also have a directory for each existing layout number. The original board analysis is authoritative. If one layout number ever refers to different placement signatures, the signature disambiguates the directory.
4. Resolve historical design IDs with `boards.functional_blocks.examples.working.folder(old_id)`. GitHub navigation ends at the technical function. Use numbered examples for source boards, including the [magnetic tile ADC](../../../parts/functional_block_analog_adc/example/example_0001/README.md). Old manufacturer navigation paths have been retired.
5. See [circuit diagrams](../circuits/README.md) for the distinction between recorded and inferred bypass capacitors.

## Rebuild and check

From the project root, with the project Python environment, run the following after updating the saved memberships.

```powershell
python -m boards.functional_blocks.examples.working plan
python -m boards.functional_blocks.squares.working
python -m boards.functional_blocks.examples.working build
python -m boards.functional_blocks.examples.navigation build
python -m boards.functional_blocks.squares.readmes
python -m boards.functional_blocks.examples.working check
python -m boards.functional_blocks.examples.navigation check
python -m pytest -q tests/test_functional_block_examples.py tests/test_functional_blocks_web.py
```

The catalogue checkpoint refreshes the published examples after writing the search records. Preserve the number registry across checkouts. Deleted or superseded example numbers remain reserved. The harvest registry, pilot library and original analyses retain their source IDs for evidence and regression checks. They are independent from the list of public part folders. An example never implies approval of an ideal design.

## Original migration

The initial conversion reduced active top-level functional parts from 31,077 to 1,467 (95.3%). The previous inventory also contained 1,209 superseded folders. Board patterns and the 1,883 project folders were outside the reduction.

Of those 1,467 functions, 1,353 have direct examples. Their 27,736 numbered designs cover 36,572 block occurrences and 30,679 placement groups. The 3,229 designs used on more than one board have a single example each. These counts describe the initial migration and measure catalogue structure, not disk savings.

Compare the [general AP2112K](../../../parts/functional_block_power_supply_linear_regulator_ap2112k/example/README.md) and [3.3 V AP2112K](../../../parts/functional_block_power_supply_linear_regulator_3_3_volt_ap2112k/example/README.md) branches. A [QT Py reset example](../../../parts/functional_block_programming_reset/example/example_0042/README.md) shows the references and the route back to the source.

The one-time migration first ran `working trial`, `working prepare` and `navigation prepare`, then `python -m boards.functional_blocks.examples.migrate`. The installer compares the original inventory with the planned membership, checks for local edits, validates placements and archives the original directories under `data_not_in_git/functional_block_examples/previous_parts` and `previous_navigation` before switching the public tree. Its progress file is `install.json`. Resume an interrupted switch with the same migration command and the same staged data. A fresh checkout of the migrated tree already contains the number registry and needs only the ordinary rebuild commands.
