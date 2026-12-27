# Wave F visual review

The 17 documentation findings passed retest. The first four batches gained 25 supply and control rows across 16 boards. The other correction adds the VOS sense role on 424502. The [review record](F-visual.json) identifies each change and preserves previous hashes.

I inspected all six contact sheets and 121 pages of 51 selected boards. These include all 13 boards labelled partial in the diagrams, all 12 source overlays and every corrected board. The circuit warnings remain open for electrical review.

## Evidence checked

* The 80 first-page PNGs match their rendered PDF pixels. Each contact sheet contains the expected scaled previews in queue order.
* Across 171 PDF pages I checked 821 cards, 5,081 ordered link targets and text regions, 5,219 plotted pad centres and 1,763 markers in 867 shared-net rows. The second GP8403 page changed during regeneration. I reopened all three pages and verified the separate VOUT0 and VOUT1 labels.
* I reconstructed positions from the converted PCB footprint rotations and translations, allowing a common origin offset per board. The 5,454 component pad centres include 3,816 on rotated footprints. Their maximum coordinate difference from the analysis was under 0.001 mm. The diagrams show assigned centres. Coincident pads such as U1 P$18 and THERMAL on a88429 project to a single position.
* Both README sets contain the same 503 named rows. I checked their terminal lists, block membership, aliases, whole-net straight-segment totals, links and separate notes for copper without assigned contacts. These totals exclude zones, arcs and via barrels. They cannot establish an endpoint path or continuity.

## Sample observations

| Contact sheet | Inspected boards | Pages | Observations |
|---|---|---:|---|
| [F01](../contacts/F01.png) | 06100a 76efbe 92f702 3f4570 c06ff6 89b582 a88429 | 12 | The MAX17048 footer flags the SDA and SCL conflict on both pages. The LM66200 map distinguishes VIN1 and VIN2. Both castellated rows sit at the charger edges. |
| [F02](../contacts/F02.png) | d053c9 f6e36e 8a645f a03977 a74c23 9cde42 bdc24b 69fea7 f4f58b 7b93a2 | 17 | The benchtop supply shows separate 12V and -12V rows. The AP3429 pair has different feedback values and a conversion warning on each page. |
| [F03](../contacts/F03.png) | 92a7c4 381cf8 268023 301799 4d845a 2f085c e8110e 60a77e 037203 | 14 | The coin cell plate retains its 12.5 and 24.5 mm discrepancy. Sew tabs on 301799 use separate + and - rows. The Mini USB card keeps the Micro USB value and explains the conflict. |
| [F04](../contacts/F04.png) | 7f8f78 2ed476 b0afee 336e10 1ca519 424502 5c63b8 0edc6b 95be97 | 33 | The two MicroMod carriers use 109.22 and 80.01 mm outlines. The SIM808 warning repeats on six pages. The Proto Doubler identifies 23 unassigned strips and three separate vias. |
| [F05](../contacts/F05.png) | 9ee84d c4fbf5 ab4e62 e3d0a2 35dcd4 3246a5 917c75 9b8a20 bd018a 52a5d4 4dc58d | 30 | The split supply separates +12V from -12V and FBP from FBN. The BQ25185 pair keeps its overlay warnings. The 3.3 V variant flags the conflicting converter and coil markings. |
| [F06](../contacts/F06.png) | 5d081c b2418a 9bd48c d98f4f 72d352 | 15 | The TPL5110 Q1 card prints 600mOhm. The STUSB4500 switch and discharge paths retain VSNK. The fifth Battery Babysitter page shows separate D+ and D- test points. |

## Retest and limits

On 8a645f the diagram already showed -12V while the two supply tables omitted it. Both now show -12V and all four fused outputs. On 301799 both tables now record the literal + and - polarity nets. On 424502 the 3.3V row includes the sense role for U2 pin 6. The split supply e3d0a2 retains both signed rails and the two distinct feedback names.

On 9bd48c the text comparison initially flagged 600mΩ. Page two prints 600mOhm with the same value. Long port lists and descriptive notes use ellipses. The linked analysis retains full values. This review covers the local static presentation. Browser interactions, remote link availability, electrical acceptance and hardware testing are outside its scope.

The first automated pass through final hash verification took 453.3 seconds including waits. PDF and preview checks took 35.4 seconds, matrix checks 17.6 seconds and sample rendering 94.9 seconds. The PCB transform and README checks together took 2.3 seconds of measured processing time. Stages overlapped.
