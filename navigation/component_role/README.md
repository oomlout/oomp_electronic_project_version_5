<!-- atlas-category:start -->
# Component role

[Atlas](../atlas/README.md) / [Component role](../../parts/component_role/README.md)

The job a component performs within one circuit. The same part can serve different roles on different nets.

**1,536 distinct boards** · component_role · [Data](../../parts/component_role/working.yaml) · [AI notes](../../parts/component_role/README_AI.md)

[See all circuit sketches](../../report/board_atlas/component_roles.png)

| Group | Boards | What to compare |
|---|---:|---|
| [Supply and bypass](../../parts/component_role_power_supply/README.md) | 1279 | Trace the regulating device and capacitors from the input rail to the load. |
| [Reset and programming](../../parts/component_role_programming/README.md) | 515 | Components that establish the reset state or let a user trigger a reset. |
| [Indication](../../parts/component_role_indicator/README.md) | 933 | Components that display a board state and set the indicator current. |
| [Bus configuration](../../parts/component_role_communication/README.md) | 558 | Parts that bias a bus or select a device address. |
| [Connector circuitry](../../parts/component_role_connector/README.md) | 278 | Components at a physical interface, including connection detection and protection. |

One board can appear in several groups.

[![Component role](../../parts/component_role/summary.svg)](../../parts/component_role/summary.svg)

## Find a component by its job

| Role | Purpose |
|---|---|
| [Local bypass capacitor](../../parts/component_role_power_supply_local_bypass_capacitor/README.md) | Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent. |
| [Reset switch](../../parts/component_role_programming_reset_switch/README.md) | Lets the user drive a reset input to its asserted level. |
| [Reset bias resistor](../../parts/component_role_programming_reset_bias_resistor/README.md) | Sets the reset line's resting voltage. |
| [Regulating element](../../parts/component_role_power_supply_regulating_element/README.md) | Maintains the output rail as the load changes. |
| [Input bypass capacitor](../../parts/component_role_power_supply_input_bypass_capacitor/README.md) | Provides local charge at the supply input. |
| [Output bypass capacitor](../../parts/component_role_power_supply_output_bypass_capacitor/README.md) | Supplies short load transients on the output side. |
| [Indicator LED](../../parts/component_role_indicator_led/README.md) | Shows power, activity or state. |
| [LED current-limiting resistor](../../parts/component_role_indicator_current_limiting_resistor/README.md) | Limits current flowing through an LED. |
| [I²C bus pull-up resistor](../../parts/component_role_communication_i2c_bus_pull_up_resistor/README.md) | Returns an open-drain bus line to its high state. |
| [Address strap](../../parts/component_role_communication_i2c_address_strap/README.md) | Selects a hardware bus address. |
| [USB receptacle](../../parts/component_role_connector_usb_receptacle/README.md) | Provides the physical USB connection. |
| [USB-C CC termination resistor](../../parts/component_role_connector_usb_cc_termination_resistor/README.md) | Biases a configuration channel for connection detection. |
| [USB data-line protection device](../../parts/component_role_connector_usb_data_line_protection/README.md) | Diverts transient energy away from the data interface. |
<!-- atlas-category:end -->
