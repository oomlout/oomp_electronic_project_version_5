# 1a3356 · OSHCamp reannotation

The native KiCad files do not carry common footprint paths. Of 25 differing references, 17 have a single counterpart with the same value, footprint and all connected pad numbers and nets. [Scoped mappings](../../../../../boards/functional_blocks/catalogue/decisions.yaml) use the PCB references. No source edits.

| Schematic net | PCB net | All PCB contacts after reannotation |
|---|---|---|
| Net-(ANT2-FEED) | ANT' | ANT1.S1 C8.2 L1.1 |
| Net-(IC4-LNA) | ANT | IC3.2 C9.2 L1.2 |
| Net-(IC4-RES12K) | N$6 | IC3.31 R6.1 |
| RST_M | N$3 | MOD1.RST |

The three ambiguous capacitor groups are C25/C27 to C12/C14 (4u7), C26/C28/C29/C32 to C13/C15/C16/C17 (100n) and C33/C34 to C10/C18 (47u). All have indistinguishable VCC and GND connections within each group. There are 96 possible pairings. An annotated source or a cross-reference from the author could resolve the individual placements. Without it, keep the board partial. A trial import reduced 205 diagnostics to 35, all on those contacts.