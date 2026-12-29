# Sensor measurement review

[Sensor navigation](../../navigation/board_pattern/sensor/README.md) · [Classification guide](../../boards/functional_blocks/PATTERN_GUIDE.md) · [Previous addresses](pattern_moves.csv)

This snapshot covers the introduction of measurement groups in the 1,883-board catalogue. Of 466 sensor boards, 415 moved into a more specific pattern. The remaining 51 include boards already in useful groups such as current and load cell. Each board counts once. The numbers describe documented examples and do not imply hardware testing.

| Family | All boards | Direct subcategories | Held at parent |
|---|---:|---:|---:|
| [Environmental](../../navigation/board_pattern/sensor/environmental/README.md) | 102 | 10 | 1 |
| [Optical](../../navigation/board_pattern/sensor/optical/README.md) | 105 | 10 | 2 |
| [Motion](../../navigation/board_pattern/sensor/motion/README.md) | 91 | 6 | 0 |
| [Gas](../../navigation/board_pattern/sensor/gas/README.md) | 50 | 11 | 2 |
| [Magnetic](../../navigation/board_pattern/sensor/magnetic/README.md) | 27 | 5 | 0 |
| [Temperature](../../navigation/board_pattern/sensor/temperature/README.md) | 36 | 5 | 0 |
| [Moisture](../../navigation/board_pattern/sensor/moisture/README.md) | 8 | 1 | 1 |
| [Heart rate](../../navigation/board_pattern/sensor/heart_rate/README.md) | 4 | 1 | 2 |

## Decisions worth preserving

- The two BME680 vendors and the owner-confirmed BME280 example `abac98` share multi-parameter environment. The two BMP384 form factors share atmospheric pressure.
- The PMS7003 adapter `2e25e9` connects an external particulate sensor. Its purpose follows that sensor. The two OpenScale boards stay with load cells despite a temperature channel.
- Keep the GM-512B breath board `d94306` at environmental pending a more specific breath or gas grouping. The Pico Board `05fc76` and MAX30105 `7adc1c` remain at optical because one narrower application is unclear. Both MQ214 variants remain at gas pending stronger target evidence.
- Under motion, compare six- and nine-axis IMUs separately. Compare standalone field sensors and compasses under magnetic. Keep sensor bus, vendor and form factor as secondary attributes.

## Other families

This counts boards at their exact path, excluding descendants. Review the largest broad groups first. For adapters, trace both connector ends and check for active translation. For GNSS, distinguish receiver boards from antennas and accessories. For audio, trace the main input and output. A large coherent group such as AVR needs a useful functional distinction before splitting.

| Purpose | Boards | Largest exact group | Boards in group |
|---|---:|---|---:|
| adapter | 133 | [adapter](../../navigation/board_pattern/adapter/README.md) | 75 |
| mcu | 204 | [mcu/avr](../../navigation/board_pattern/mcu/avr/README.md) | 60 |
| display | 161 | [display/tft](../../navigation/board_pattern/display/tft/README.md) | 43 |
| gnss | 58 | [gnss](../../navigation/board_pattern/gnss/README.md) | 42 |
| audio | 78 | [audio](../../navigation/board_pattern/audio/README.md) | 36 |
| lighting | 81 | [lighting/addressable_led](../../navigation/board_pattern/lighting/addressable_led/README.md) | 34 |
| power | 95 | [power/battery/charger](../../navigation/board_pattern/power/battery/charger/README.md) | 29 |
| drive | 63 | [drive/motor](../../navigation/board_pattern/drive/motor/README.md) | 23 |
| interface | 135 | [interface/usb_uart](../../navigation/board_pattern/interface/usb_uart/README.md) | 23 |
| prototyping | 21 | [prototyping](../../navigation/board_pattern/prototyping/README.md) | 21 |
| radio | 84 | [radio](../../navigation/board_pattern/radio/README.md) | 20 |
| input | 87 | [input](../../navigation/board_pattern/input/README.md) | 19 |
| clock | 24 | [clock/realtime](../../navigation/board_pattern/clock/realtime/README.md) | 15 |
| analog | 35 | [analog/adc](../../navigation/board_pattern/analog/adc/README.md) | 13 |
| controller | 36 | [controller](../../navigation/board_pattern/controller/README.md) | 11 |
| data_logger | 17 | [data_logger](../../navigation/board_pattern/data_logger/README.md) | 9 |
| non_electrical | 14 | [non_electrical/artwork](../../navigation/board_pattern/non_electrical/artwork/README.md) | 8 |
| security | 8 | [security/authentication](../../navigation/board_pattern/security/authentication/README.md) | 4 |
| storage | 14 | [storage](../../navigation/board_pattern/storage/README.md) | 4 |
| programming | 13 | [programming](../../navigation/board_pattern/programming/README.md) | 3 |
| test | 4 | [test/fixture](../../navigation/board_pattern/test/fixture/README.md) | 3 |
| imaging | 2 | [imaging](../../navigation/board_pattern/imaging/README.md) | 2 |
| logic | 5 | [logic/shift_register](../../navigation/board_pattern/logic/shift_register/README.md) | 2 |

The 45 projects awaiting classification remain on the [root page](../../navigation/board_pattern/README.md).
