# Three-axis accelerometers

X, Y and Z are listed in that order. Track lengths are per complete net. They exclude zones, arcs and via barrels. Values are preserved as drawn.

| Board | Sensor pins | Header contacts | Capacitors to ground | Track lengths in mm |
|---|---|---|---|---|
| [adafruit ADXL335](../../../../../parts/oomp_project_github_adafruit_adafruit_analog_accelerometers_pcbs_adafruit_adxl335_current/README.md) | 12, 10, 8 | JP2.6, JP2.5, JP2.4 | C4 0.1uF, C3 0.1uF, C2 0.1uF | 11.15, 8.68, 8.96 |
| [sparkfun ADXL335 Breakout](../../../../../parts/oomp_project_github_sparkfun_adxl335_breakout_adxl335_breakout_current/README.md) | 12, 10, 8 | SL1.4, SL1.3, SL1.2 | C4 0.1uF, C3 0.1uF, C1 0.1uF | 6.83, 6.92, 10.97 |
| [adafruit ADXL377](../../../../../parts/oomp_project_github_adafruit_adafruit_analog_accelerometers_pcbs_adafruit_adxl377_current/README.md) | 5, 4, 16 | JP2.7, JP2.6, JP2.5 | C3 0.01uF, C2 0.01uF, C1 0.01uF | 12.99, 12.86, 14.74 |
| [sparkfun ADXL377 Breakout](../../../../../parts/oomp_project_github_sparkfun_adxl377_breakout_adxl377_breakout_current/README.md) | 5, 4, 16 | JP1.3, JP1.4, JP1.5 | C1 10nF, C2 10nF, C3 10nF | 7.84, 13.77, 23.02 |
| [sparkfun ADXL337 Breakout](../../../../../parts/oomp_project_github_sparkfun_adxl337_breakout_adxl337_breakout_current/README.md) | 5, 4, 16 | JP1.3, JP1.4, JP1.5 | C1 10nF, C2 10nF, C3 10nF | 7.84, 13.77, 23.02 |

The ADXL335 projects share the axis pins and capacitor values. The Adafruit version includes a regulator, and its schematic identifies a generic ADXL33X. The SparkFun board takes VCC directly.

The ADXL377 examples use equivalent 10 nF shunts and opposite header ordering. Adafruit adds regulation. The SparkFun ADXL337 shares its header and recorded track geometry with the SparkFun ADXL377. The sensing devices remain distinct.
