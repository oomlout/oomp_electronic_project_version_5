# Verispeed

A MIDI controller with 12 keys, 2 knobs and a screen. The firmware sends the keys as MIDI notes to music programs on a laptop.

![3D view of the Verispeed board, seen from the front](images/4/1.png)

Verispeed is one circuit board (PCB). It has no case. The 12 keys have the layout of one piano octave: 7 white keys and 5 black keys. The screen is in the center. There is one knob on each side of the screen.

The board has no speaker, so it does not make sound. It is a MIDI device. Connect it to a laptop with a USB-C cable. A music program on the laptop makes the sound. The program can be a DAW (digital audio workstation) or a software synthesizer.

The ESP32-S3 chip on the board also supports Bluetooth LE. The firmware does not use it.

Status: The design is finished and has no errors. The firmware is simple. It reads the 12 keys and sends them as MIDI notes over USB. The firmware builds without errors. The board is not built yet, so the firmware has not run on the real board.

## Hardware

- 12 keys (MX-style switches), with 1 diode for each key
- 2 rotary encoders with a push button
- 2 inch color screen, 240 x 320 pixels
- ESP32-S3 module with USB and Bluetooth LE (8 MB flash, 2 MB PSRAM)
- Power from USB-C or from a 1-cell LiPo battery
- Battery charger on the board (200 mA)
- BOOT button, RESET button, serial header and 5 test points
- Board size 155 mm x 99 mm, 2 layers, 4 holes for M3 screws

## Firmware

The firmware is in the folder `firmware-v2`. It is simple. It reads the 12 keys and sends them as MIDI notes over USB.

- A key press sends a MIDI Note On message. A key release sends a Note Off message.
- Each key has one note, from middle C (note 60) to B (note 71). The notes follow the piano layout of the keys. The table in the section Keys and notes shows all 12 notes.
- The MIDI channel is 1. The velocity is 100.
- The USB name of the board is Verispeed.
- The code ignores contact bounce. A key must stay in its new state for 5 ms.
- The firmware also prints each key event on the serial port at 115200 baud. This helps with tests.

The firmware does not use the 2 knobs, the screen, the battery level or Bluetooth. The hardware for them is on the board.

The firmware builds without errors. It has not run on the real board yet, because the board is not built.

### Build and upload

You need VS Code with the PlatformIO extension.

1. Open the folder `firmware-v2` in VS Code.
2. Click the check mark (Build). The first build downloads about 800 MB.
3. Hold the BOOT button, push the RESET button, then click the arrow (Upload).

The firmware was built with the pioarduino platform release 55.03.312-1 (Arduino core 3.3.12). The file `platformio.ini` names this release. Newer releases are not tested.

Known problem: On a new PlatformIO install, a build can stop with the error `IncompatiblePlatform` and the text `6.2.0-post.1`. This is a bug in this platform release. Run this command one time, then build again:

```powershell
& "$env:USERPROFILE\.platformio\penv\Scripts\python.exe" -m pip install pioarduino==6.2.0
```

On macOS and Linux, use `~/.platformio/penv/bin/python` in place of the Python path above.

## How the board works

- Power: USB-C gives 5 V. A diode (D1) sends the 5 V to the system rail (SYS). The regulator U4 makes 3.3 V from SYS.
- Power source: When USB is connected, the P-MOSFET Q1 disconnects the battery. When USB is not connected, Q1 connects the battery.
- Battery: The charger U3 charges the battery at 200 mA. The red LED D2 is on while the battery charges. The slide switch SW4 disconnects the battery from the board. The charger still works when SW4 is off.
- Battery level: R6 and R7 divide the battery voltage by 2. GPIO1 reads the result. Multiply the value by 2 to get the battery voltage.
- USB: U2 protects the USB data lines from static electricity. R1 and R2 tell a USB-C power source to give 5 V. The ESP32-S3 has native USB, so it can be a USB-MIDI device with no extra chip.
- Keys: The 12 keys are in a matrix of 3 rows and 4 columns. The diode of each key points from the column to the row.
- Screen: The screen connects to the header J4 and uses the default SPI pins. GPIO14 controls the backlight.
- Loading firmware: To load new firmware, hold the BOOT button (SW2) and push the RESET button (SW1). The ESP32-S3 then waits for new firmware on USB. The header J3 has GND, TX and RX for a serial adapter.
- Test points: TP1 is 5 V from USB. TP2 is the battery. TP3 is SYS. TP4 is 3.3 V. TP5 is GND.

## Pictures

The first picture on this page is a 3D view of the board. It comes from the 3D viewer in KiCad.

This is the schematic (the circuit diagram). The file is [images/schematic.png](images/schematic.png). Open it to zoom in.

![Schematic of the Verispeed circuit](images/schematic.png)

This picture shows the wires of the PCB. Red wires are on the top side. Blue wires are on the bottom side. The picture does not show the ground fill.

![PCB wires, red on the top side and blue on the bottom side](images/4/2.png)

The flag and the signature are on the silkscreen (the white print on the board). Their SVG files are in [pcb-v2/silkscreen-art](pcb-v2/silkscreen-art/).

![Close-ups of the Hack Club flag and the signature on the silkscreen](images/4/3.png)

The board is not built yet. There is no photo of a real board.

## Pin map

The firmware uses only the key rows and columns.

| Function | ESP32-S3 GPIO |
|---|---|
| Key rows ROW1, ROW2, ROW3 | 4, 5, 6 |
| Key columns COL1, COL2, COL3, COL4 | 7, 15, 16, 17 |
| Encoder 1: A, B, button | 18, 21, 38 |
| Encoder 2: A, B, button | 47, 48, 2 |
| Screen: MOSI, SCK, CS, DC, RST, backlight | 11, 12, 10, 9, 8, 14 |
| Battery level (half of the battery voltage) | 1 |
| USB D-, D+ | 19, 20 |
| Serial header J3: TX, RX | 43, 44 |
| BOOT button | 0 |
| RESET button | EN |

## Keys and notes

Each key connects a column to a diode. The diode connects to the row. Each key sends one MIDI note. The last column shows the note name and the note number.

| Key | Row | Column | Position | Note |
|---|---|---|---|---|
| K1 | ROW1 | COL1 | 1st white key (left) | C (60) |
| K5 | ROW2 | COL1 | 2nd white key | D (62) |
| K2 | ROW1 | COL2 | 3rd white key | E (64) |
| K6 | ROW2 | COL2 | 4th white key | F (65) |
| K3 | ROW1 | COL3 | 5th white key | G (67) |
| K7 | ROW2 | COL3 | 6th white key | A (69) |
| K4 | ROW1 | COL4 | 7th white key (right) | B (71) |
| K9 | ROW3 | COL1 | 1st black key (left) | C# (61) |
| K10 | ROW3 | COL2 | 2nd black key | D# (63) |
| K11 | ROW3 | COL3 | 3rd black key | F# (66) |
| K12 | ROW3 | COL4 | 4th black key | G# (68) |
| K8 | ROW2 | COL4 | 5th black key (right) | A# (70) |

## Open the design

Open `pcb-v2/audio.kicad_pro` in KiCad 10. Keep the files and folders of `pcb-v2` together.

To run the checks from the command line:

```bash
cd pcb-v2
kicad-cli sch erc audio.kicad_sch
kicad-cli pcb drc --refill-zones --schematic-parity audio.kicad_pcb
```

ERC shows 0 violations. DRC shows 0 errors, 0 unconnected items and 0 differences from the schematic. DRC also shows 21 warnings. All 21 warnings are about the silkscreen.

## Files

```
firmware-v2/
  platformio.ini        build settings
  src/main.cpp          firmware code
pcb-v2/
  audio.kicad_pro       project file (open this file)
  audio.kicad_sch       schematic
  audio.kicad_pcb       PCB layout
  fp-lib-table          list of footprint libraries
  verispeed-v2.pretty/  custom footprints
  3dmodels/             3D models of the encoder and the screen
  silkscreen-art/       SVG files of the flag and the signature
images/                 pictures for this page and the journal
bom.csv                 bill of materials (parts, prices, links)
JOURNAL.md              development log
```

## Bill of Materials (BOM)

This table is also in the file [bom.csv](bom.csv). The prices are from 21 November 2026. Check the stock again before you order.

Qty is the number of parts that the board needs. Buy is the number of parts that you must buy. Some shops sell small parts only in packs, so Buy can be more than Qty. The price is for the Buy amount. The total does not include the PCB or shipping.

| Qty | Part | Reference | Buy | Price (USD) | Link |
|---|---|---|---|---|---|
| 1 | ESP32-S3-WROOM-1-N8R2 module | U5 | 1 | 4.54 | [LCSC C2913204](https://www.lcsc.com/product-detail/C2913204.html) |
| 1 | MCP73831T-2ATI/OT battery charger | U3 | 1 | 1.16 | [LCSC C14879](https://www.lcsc.com/product-detail/C14879.html) |
| 1 | AP2112K-3.3TRG1 3.3 V regulator | U4 | 5 | 0.84 | [LCSC C51118](https://www.lcsc.com/product-detail/C51118.html) |
| 1 | USBLC6-2SC6 USB protection | U2 | 5 | 0.79 | [LCSC C7519](https://www.lcsc.com/product-detail/C7519.html) |
| 1 | AO3401A P-MOSFET | Q1 | 5 | 0.41 | [LCSC C15127](https://www.lcsc.com/product-detail/C15127.html) |
| 12 | 1N4148W diode | D3 to D14 | 50 | 0.62 | [LCSC C81598](https://www.lcsc.com/product-detail/C81598.html) |
| 1 | SS14 Schottky diode | D1 | 50 | 0.97 | [LCSC C2480](https://www.lcsc.com/product-detail/C2480.html) |
| 1 | KT-0603R red LED, 0603 | D2 | 100 | 0.77 | [LCSC C2286](https://www.lcsc.com/product-detail/C2286.html) |
| 1 | USB4085-GF-A USB-C socket | J1 | 1 | 1.41 | [LCSC C7095263](https://www.lcsc.com/product-detail/C7095263.html) |
| 1 | B2B-PH-K-S battery socket (JST PH) | J2 | 20 | 0.71 | [LCSC C131337](https://www.lcsc.com/product-detail/C131337.html) |
| 1 | 1 x 3 pin header, 2.54 mm | J3 | 20 | 0.59 | [LCSC C49257](https://www.lcsc.com/product-detail/C49257.html) |
| 1 | 1 x 8 pin header, 2.54 mm, long pins | J4 | 10 | 0.52 | [LCSC C492407](https://www.lcsc.com/product-detail/C492407.html) |
| 2 | B3F-1000 push button | SW1, SW2 | 5 | 0.91 | [LCSC C93157](https://www.lcsc.com/product-detail/C93157.html) |
| 1 | SK-12D02-G050 slide switch | SW4 | 5 | 0.65 | [LCSC C5211273](https://www.lcsc.com/product-detail/C5211273.html) |
| 2 | EC11E15244G1 rotary encoder | ENC1, ENC2 | 2 | 4.83 | [LCSC C370970](https://www.lcsc.com/product-detail/C370970.html) |
| 2 | 100 nF capacitor, 0603 | C5, C6 | 100 | 0.64 | [LCSC C1591](https://www.lcsc.com/product-detail/C1591.html) |
| 2 | 1 uF capacitor, 0603, 16 V | C3, C7 | 50 | 0.39 | [LCSC C1592](https://www.lcsc.com/product-detail/C1592.html) |
| 2 | 4.7 uF capacitor, 0805 | C1, C2 | 20 | 0.69 | [LCSC C1779](https://www.lcsc.com/product-detail/C1779.html) |
| 1 | 10 uF capacitor, 0805 | C4 | 20 | 0.63 | [LCSC C15850](https://www.lcsc.com/product-detail/C15850.html) |
| 1 | 1 kOhm resistor, 0603 | R5 | 100 | 0.16 | [LCSC C21190](https://www.lcsc.com/product-detail/C21190.html) |
| 1 | 4.99 kOhm resistor, 0603 | R4 | 100 | 0.21 | [LCSC C23046](https://www.lcsc.com/product-detail/C23046.html) |
| 2 | 5.1 kOhm resistor, 0603 | R1, R2 | 100 | 0.15 | [LCSC C23186](https://www.lcsc.com/product-detail/C23186.html) |
| 2 | 10 kOhm resistor, 0603 | R8, R9 | 100 | 0.17 | [LCSC C25804](https://www.lcsc.com/product-detail/C25804.html) |
| 3 | 100 kOhm resistor, 0603 | R3, R6, R7 | 100 | 0.30 | [LCSC C25803](https://www.lcsc.com/product-detail/C25803.html) |
| 1 | Waveshare 2 inch LCD module, 240 x 320, SPI (SKU 17344) | display on J4 | 1 | 10.99 | [Waveshare](https://www.waveshare.com/2inch-lcd-module.htm) |
| 1 | LiPo battery, 3.7 V, 1200 mAh, JST-PH plug (Adafruit 258) | battery on J2 | 1 | 9.95 | [Adafruit](https://www.adafruit.com/product/258) |
| 12 | Kailh Linear Red key switches, MX style, 12 pack (Adafruit 5122) | K1 to K12 | 12 | 7.95 | [Adafruit](https://www.adafruit.com/product/5122) |
| 12 | Translucent keycaps for MX switches, 10 pack (Adafruit 4956) | K1 to K12 | 20 | 9.90 | [Adafruit](https://www.adafruit.com/product/4956) |
| 2 | Anodized aluminum knob, black, 20 mm, for a 6 mm shaft (Adafruit 5527) | ENC1, ENC2 | 2 | 5.90 | [Adafruit](https://www.adafruit.com/product/5527) |
| 1 | Circuit Playground Bolt-On Kit: 6 M3 brass standoffs (12 mm) and 12 M3 screws (5 mm) (Adafruit 3816) | H1 to H4 | 1 | 3.95 | [Adafruit](https://www.adafruit.com/product/3816) |
| 1 | White Nylon Screw and Mounting Kit, M2, 260 pieces (DFRobot FIT0666) | display mount | 1 | 9.90 | [DFRobot](https://www.dfrobot.com/product-2024.html) |
| | Total, without PCB and shipping | | | 81.60 | |

R4 is 5 kOhm in the schematic. The table has 4.99 kOhm, the nearest standard value.

Warning: On J2, pin 1 is plus and pin 2 is minus. Some batteries have the wires in the opposite order. Use a multimeter to check the plug before you connect the battery.

## Credits

- The Hack Club flag is from [assets.hackclub.com](https://assets.hackclub.com/).
- The 3D models of the Alps encoder and the Waveshare screen are from the makers. The other 3D models are from the KiCad library.
- The firmware uses the Arduino core for the ESP32 from Espressif. It is built with PlatformIO and the pioarduino platform.

## License

MIT License. See [LICENSE](LICENSE).
