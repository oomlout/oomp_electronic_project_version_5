# Flora ICSP header recheck

Both [G12 contact tiles](../contacts/G12.png) match the prior renders. I checked the two newly listed JP1 headers on the original Flora and Flora 2, separately from the 104 Wave L assignments. Each README and README_AI entry links to the matching ICSP block. Both rows identify SPI programming and say that pin 2 has no assigned supply.

| Board | Block on page 4 | PDF links | Prior analysis SHA-256 | Updated analysis SHA-256 |
|---|---|---:|---|---|
| [c3475d](../../../../../parts/oomp_project_github_adafruit_adafruit_flora_mainboard_adafruit_flora_mainboard_current/oomp_normalized/presentation/functional_blocks.html#B19) | B19 | 126 | `d4fd51525f2300755c371cc7364cecb9b8d30afccd6a09219436e83f48864721` | `15ee19363b0238a464aa45d7f64c37b597f7a80c3f647b40ed21157da0825991` |
| [f05299](../../../../../parts/oomp_project_github_adafruit_adafruit_flora_mainboard_adafruit_flora_mainboard_2_current/oomp_normalized/presentation/functional_blocks.html#B20) | B20 | 131 | `7c8aa43ffa1bf3256b93cad8410b558aee2d9b321a9a1e69abf31197b7d89d72` | `147ce10a2fe4525e72851a8124d23ed27648d3358db83c08f410234271d7224e` |

## Contacts and warnings

- JP1 pins 1, 3, 4, 5 and 6 carry MISO, SCK, MOSI, reset and ground respectively. The unconnected marker on pin 2 corresponds to a pad with no assigned net. This record does not establish a target supply.
- Both sources label IC1 pin 10 as `PB2(PDI/MISO)`. The schematic and board connect it to MOSI on JP1 pin 4. IC1 pin 11 carries MISO to JP1 pin 1. The viewer preserves the original pin names.
- The second mainboard retains its Mini-B versus Micro USB 20329 warning on both the opening and final pages. It remains partial.

## Checks

I inspected both contact tiles and rendered pages 1 and 4 of each diagram. Checks covered all 8 pages and 257 hierarchy links. The long sew tab lists on page 1 end with ellipses. Each complete list remains in the viewer. The two diagrams, preview images, block IDs, layouts, components, evidence, routes and board outlines retained their fingerprints.

The baseline was captured at 02:47:35 UTC and the final comparison finished at 03:01:18 UTC on 27 December 2026. The measured checks took 2.70 seconds. These observations concern CAD presentation only.
