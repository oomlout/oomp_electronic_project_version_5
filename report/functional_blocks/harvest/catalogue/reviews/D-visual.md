# Wave D visual review

**No rendering defects found.** I inspected eight batch contact sheets and all 116 pages of 60 sampled boards. The samples include all 16 partials, all 6 mechanical boards and all 12 rebuilt boards. The [per-board record](D-visual.json) preserves file hashes, review times, source warnings and replaced results.

## What changed

The first pass had 24 partials. The following eight boards now show the Eagle source overlay notice on every page. The earlier converted-sheet warnings remain in the review history.

- Cupcade f1f7d9, LED adapter daddf8, Cobbler ed1169 and Pi STEMMA ebf53f had supply or connector mapping differences. The rebuilt LED matrix now lists six separate nets.
- Keyboard 1846ab and Lily Mini dc39eb had shield discrepancies. Button board 73382d flagged S3 copper and solenoid board 8697da flagged two supply pins.
- Four other retests show the paired package footprints on 9bd5a1 and cfc858, the JP2 switch on 892843 and four electrical standoffs on page two of f65a9d. The SIK DIP drawing ends at B72 on page 12.

## Reading the sheets

- The model MCP4725 remains visible on 2494f5. The title ends partway through Qwiic. B1 on dc39eb and 85f9ab abbreviates the sew tab list and 4eedeb shortens a ring net. Consult the saved analysis for complete references and net names.
- The ground plate df9be8 requires antenna review. The two via arrays f5fe5b and fa7c6e lack schematic pin assignments. These three zero-block pages carry their specific warnings in the footer. The evidence box still has generic wording.
- The two separate outlines on 73f71d match the Eagle dimension layer. The left outline has 12 line segments and all four connectors. The star on the right has ten segments. The five holes on 52f4eb agree with the Eagle board.

## Scope and timing

I checked 391 pages, 1,727 cards, 10,681 mapped pad centres, 3,492 coloured markers in 1,611 shared-net rows and 10,049 ordered PDF links against the saved analyses. The PNGs match the rendered first pages and the contact tiles match the PNGs. These checks cover the published projection. Browser interaction, remote availability, electrical acceptance and hardware testing are outside this review.

Elapsed time was 765.0 seconds including waits. The initial automated pass took 89.7 seconds, completed matrix checks took 128.7 seconds, selective verification took 29.5 seconds and sample rendering took 154.9 seconds. Some checks overlapped.

## Sample observations

Observations include the first-pass warnings described above. Page counts cover the final sample once.

| Batch | Sample IDs | Pages | Observation |
|---|---|---:|---|
| [D01](../contacts/D01.png) | 60bece f1f7d9 132808 b7835b 56f187 9bd5a1 | 10 | The inverter and Cupcade warnings repeat on each page. The 50-pin FPC pad row is centred between the headers. The Qwiic singleton has an evidence note. The SOIC8 sheet shows four adapter sections. |
| [D02](../contacts/D02.png) | daddf8 ed1169 805be8 49c7e7 ebf53f cc5ea6 53b2a4 468122 cfc858 | 15 | The 5050 LED and both Pi boards use short warning excerpts. D3 and LED1 conflicts fit on both pages. The ADS1015 and ADS1115 titles and B3 descriptions differ. The ADS1115 and TJA1051T/3 notes flag the library symbols. |
| [D03](../contacts/D03.png) | 204662 287d72 2db3b8 52dd4b 7c8188 32affd 8776b1 adfaa1 | 12 | Both flash symbols and the TSMP and HIH discrepancies appear in footers. The switched coin holder adds B3. All seven hub connector references fit. MAX4544 and TPL5110 retain the identity notes. |
| [D04](../contacts/D04.png) | 52f4eb ef78d0 d80f43 73f71d 540383 7e3bca e4112f 66f9ca 892843 | 10 | The mechanical sheet shows five holes. The 3.3 V and 5 V titles have separate suffix warnings. The four star variants retain their distinct outlines. Both LTC3588 pages flag PGOOD on EN. |
| [D05](../contacts/D05.png) | 1d883e 65a686 0de47f c381f2 4eedeb | 7 | The shift register shows 74LS595D below a 74HC595 title with a warning. Both Neo Key layouts keep their distinct holes and switch values. The TRRS sheet shows two rings. The TRS outline retains both breakaway tabs. |
| [D06](../contacts/D06.png) | 1846ab 73382d b37b1b 986f04 c5ecba c05c24 5f36bb 8697da 2df3b9 | 28 | The three plates and alignment jig have evidence captions and zero blocks. Keyboard shield, button copper, AP3602 and solenoid issues are visible. The 100 Alphabet blocks span 17 pages with an unassigned pad warning through B100. |
| [D07](../contacts/D07.png) | 2494f5 e05a59 29bd80 df9be8 b9cbac 96597e f4f799 f65a9d | 20 | The MCP4725 model fits ahead of the shortened Qwiic suffix. R1 has a printed value warning. The ruler and ground plate have different review states. Six sew pads share one card. The DE9 pair reverses the staggered rows. |
| [D08](../contacts/D08.png) | f5fe5b dc39eb 85f9ab fa7c6e 61f923 ab1685 | 14 | The Minty and PTH sheets flag via arrays. Both Lily boards shorten B1 sew tab lists. The full and half Pi boards each show one 26-terminal block. |
