# 3x Soldered USB-C male connector breakout Hardware Design

## About the Product

| <img src="OUTPUTS/V1.1/333156.webp" alt="3x Soldered USB-C male connector breakout" width="500"> |
| :----------------------------------------------------------: |

The USB-C Male Connector Breakout puts a USB-C plug on a small board and brings its contacts out to two 5-pin headers. You plug it straight into a USB-C port and reach VUSB, GND and the signal lines on a breadboard or in your own wiring, without cutting up a cable.

There is no regulator, resistor or protection on the board, so every pin connects straight to the plug: VUSB, GND, CC1, D+, D-, SBU1 and the SuperSpeed pair TX1+/TX1- and RX1+/RX1-. CC1 has no pull-down fitted. A USB-C charger or port switches VUSB on only when it sees a 5.1 kΩ resistor from CC1 to GND, so you add that resistor yourself or connect a USB PD controller to CC1.

Two 5-pin 2.54 mm male headers ship unsoldered. Solder them on for a breadboard, or wire straight to the pads. Two 3.2 mm mounting holes let you screw the board down. The board measures 22 x 22 mm.

---

## Repository Contents

This repository contains all design files for 3x Soldered USB-C male connector breakout, organized as follows:

- **`CAD` folder**: Contains KiCAD design files, including:
  - Schematics
  - PCB layout
  - Panel PCB layout
  - Source 3D files in Fusion360, if any
  - All files are sorted by version with a detailed change log.
- **`OUTPUTS` folder**: Includes all production-ready files, such as:
  - Bill of Materials (BOM) and interactive BOM (iBOM)
  - PDF versions of schematics
  - 3D `.step` file of the board
  - 3D-printable models
  - Gerber files for PCB manufacturing
  - Image of the pinout of the board
  - Product image
  - Compliance, legal and generic sales documents

Refer to the Change Log below for details about updates between versions.

---

## Change Log

### V1.1

- **Changed** (02.12.2026.): Panel size and PCB number per panel

### V1.0

- **Changed** (02.12.2026.): initial document

---

## Learn More About the Product

Beyond the repository, explore the following resources:

### Soldered Community

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://pub-1e9c6512f8294101bbc65d414a93cf8c.r2.dev/hardware/readme/soldered-community-white.svg">
  <img src="https://pub-1e9c6512f8294101bbc65d414a93cf8c.r2.dev/hardware/readme/soldered-community-purple.svg" width="220" alt="Soldered Community" align="left">
</picture>

Soldered Community is your go-to place for technical support. Our engineers track and answer all questions posted there, and it’s a great space for the maker community. Get answers to your questions and solutions for your challenges at [Soldered Community](https://community.soldered.com).

### solde.red

solde.red is an ultimate URL shortener and information hub. Access it by typing solde.red/ followed by your product SKU, e.g., [solde.red/333156](https://solde.red/333156), to find getting-started guides, datasheets, open-source hardware and software files, certifications, images, pinouts, and more.

---

## Contributing

Contributions are welcome! Here’s how you can get involved:

- Submit pull requests to enhance the design or fix issues.
- Report bugs or problems by opening an issue.

We encourage community collaboration to make this product even better.

---

## About Soldered

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://pub-1e9c6512f8294101bbc65d414a93cf8c.r2.dev/hardware/readme/soldered-white.svg">
  <img src="https://pub-1e9c6512f8294101bbc65d414a93cf8c.r2.dev/hardware/readme/soldered-purple.svg" alt="Soldered" width="400">
</picture>

[Soldered for Makers](https://soldered.com) specializes in designing and manufacturing electronic products tailored for enthusiasts, ranging from hobbyists to professionals. Our portfolio includes electronic boards, sensors, and actuators that are widely utilized in fields such as microelectronics, mechatronics, robotics, programming, and IoT. Every product we offer is designed in-house and built upon open-source hardware and software platforms. Proudly certified and manufactured within the European Union, our catalog likely includes the product you need for your project.

We complement these products with comprehensive tutorials and manuals, product descriptions, schematics, programming codes, and project examples. Our round-the-clock [customer and technical support](https://community.soldered.com) is available for all our products, irrespective of the sales channel. Soldered’s success and services reflect our maker community’s unwavering [trust](https://www.trustpilot.com/review/soldered.com), for which we are deeply grateful. Join our community and create using Soldered products.

---

## License

All Soldered open-source hardware (OSH) is under The TAPR Open Hardware License. Read more in the LICENSE file located in this repository.

**Disclaimer:**

No warranty - all designs in this repository are distributed in the hope that they will be useful, but without any warranty. They are provided "AS IS", therefore without warranty of any kind, either expressed or implied. The entire quality and performance of what you do with the contents of this repository are your responsibility. In no event Soldered Electronics will be liable for your damages, or losses, including any general, special, incidental, or consequential damage arising out of the use or inability to use the contents of this repository. 

---

## Have fun!

Thank you for your support from your fellow makers at Soldered Electronics.

Happy Making!

