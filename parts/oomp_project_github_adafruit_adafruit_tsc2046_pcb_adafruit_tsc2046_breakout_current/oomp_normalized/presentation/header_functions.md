# Adafruit TSC2046 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · SPI access

Access the synchronous serial bus · Exposes AUX, BUSY, CS, GND, MISO, MOSI, SCK and more · connects to IC1 TSC2046PW

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | AUX | IC1.8 (AUX) |
| 8 | BUSY | IC1.13 (BUSY) |
| 6 | CS | IC1.15 (CS), R1.1 |
| 2 | GND | C1.2, C2.2, C3.2, IC1.6 (GND) |
| 4 | MISO | IC1.12 (DOUT) |
| 5 | MOSI | IC1.14 (DIN) |
| 3 | SCK | IC1.16 (DCLK) |
| 9 | VBAT | IC1.7 (VBAT) |
| 1 | VDD | C1.1, C2.1, C3.1, IC1.1 (VCC), IC1.10 (IOVDD), R1.2 |
| 11 | VREF | IC1.9 (VREF) |
| 7 | ~{PENIRQ} | IC1.11 (~{PENIRQ}) |

## JP4 · Positive touch electrodes

X+ and Y+ reach the touchscreen contacts and matching IC1 inputs.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | X+ | IC1.2 (X+), U$7.1 (4) |
| 2 | Y+ | IC1.3 (Y+), U$7.2 (3) |

## JP5 · Negative touch electrodes

X- and Y- reach the touchscreen contacts and matching IC1 inputs.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | X- | IC1.4 (X-), U$7.3 (2) |
| 1 | Y- | IC1.5 (Y-), U$7.4 (1) |
