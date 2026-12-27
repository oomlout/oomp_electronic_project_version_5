# OSHCamp 2023 Badge · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** missing pad C25.1 · split or absent net GND at C25.1 · missing pad C25.2 · split or absent net VCC at C25.2 · missing pad C26.1 · split or absent net GND at C26.1 · missing pad C26.2 · split or absent net VCC at C26.2 · missing pad C27.1 · split or absent net GND at C27.1 · missing pad C27.2 · split or absent net VCC at C27.2 · missing pad C28.1 · split or absent net GND at C28.1 · missing pad C28.2 · split or absent net VCC at C28.2 · missing pad C29.1 · split or absent net GND at C29.1 · missing pad C29.2 · split or absent net VCC at C29.2 · missing pad C32.1 · split or absent net GND at C32.1 · missing pad C32.2 · split or absent net VCC at C32.2 · missing pad C33.2 · split or absent net GND at C33.2 · missing pad C33.1 · split or absent net VCC at C33.1 · missing pad C34.2 · split or absent net GND at C34.2 · missing pad C34.1 · split or absent net VCC at C34.1 · terminal difference GND [('C10', '2'), ('C12', '1'), ('C13', '1'), ('C14', '1'), ('C15', '1'), ('C16', '1'), ('C17', '1'), ('C18', '2'), ('C25', '1'), ('C26', '1'), ('C27', '1'), ('C28', '1'), ('C29', '1'), ('C32', '1'), ('C33', '2'), ('C34', '2')] · terminal difference VCC [('C10', '1'), ('C12', '2'), ('C13', '2'), ('C14', '2'), ('C15', '2'), ('C16', '2'), ('C17', '2'), ('C18', '1'), ('C25', '2'), ('C26', '2'), ('C27', '2'), ('C28', '2'), ('C29', '2'), ('C32', '2'), ('C33', '1'), ('C34', '1')] · PCB electrical contacts without schematic membership · Unproven parallel capacitor references and alternative ESP sites. Confirm schematic to PCB association and population.

## J1 · Serial boot

PC_RX and PC_TX join AUTORST_BOOT and AUTORST_EN. Check the selected processor and VCC.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | /AUTORST_BOOT | Q1.3 (C), SJ4.1 |
| 1 | /AUTORST_EN | Q2.3 (C), SJ1.2 |
| 3 | /PC_RX | IC1.3 (RXD), SJ2.2 |
| 5 | /PC_TX | IC1.2 (TXD), SJ3.2 |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C8.1, C9.1, C7.1, C11.1, C25.1, C26.1 and 52 more in the pin evidence |
| 2 | VCC | C2.1, C3.1, C25.2, C26.2, C27.2, C28.2, C29.2, C19.1, C32.2, C33.1, C34.1, CON2.2 (V+) and 27 more in the pin evidence |
