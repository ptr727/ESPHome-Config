"""EasyStart (Micro-Air soft-starter) BLE client component for ESPHome.

One instance per module: connects to the Laird VSP service, polls {"Cmd": ReadLive}, and
publishes the decoded live frame. Configure as a single mapping or a list (one per module).
See ../../PROTOCOL.md.
"""

import esphome.codegen as cg  # pyright: ignore[reportMissingTypeStubs]  # esphome ships no py.typed
import esphome.config_validation as cv  # pyright: ignore[reportMissingTypeStubs]  # esphome ships no py.typed
from esphome.components import ble_client  # pyright: ignore[reportMissingTypeStubs]  # esphome ships no py.typed
from esphome.const import (  # pyright: ignore[reportMissingTypeStubs]  # esphome ships no py.typed
    CONF_FREQUENCY,
    CONF_ID,
    DEVICE_CLASS_CURRENT,
    DEVICE_CLASS_DURATION,
    DEVICE_CLASS_FREQUENCY,
    DEVICE_CLASS_POWER,
    DEVICE_CLASS_RUNNING,
    STATE_CLASS_MEASUREMENT,
    STATE_CLASS_TOTAL_INCREASING,
    UNIT_AMPERE,
    UNIT_EMPTY,
    UNIT_HERTZ,
    UNIT_SECOND,
    UNIT_WATT,
)

from .codegen_types import (
    Config,
    binary_sensor_schema,
    declare_id,
    ensure_list,
    extend,
    new_binary_sensor,
    new_sensor,
    new_text_sensor,
    optional_float,
    polling_component_schema,
    register_ble_node,
    register_component,
    sensor_schema,
    text_sensor_schema,
)

CODEOWNERS = ["@ptr727"]
DEPENDENCIES = ["ble_client"]
AUTO_LOAD = ["binary_sensor", "sensor", "text_sensor"]

CONF_CURRENT = "current"
CONF_POWER = "power"
CONF_LINE_VOLTAGE = "line_voltage"
CONF_POWER_FACTOR = "power_factor"
CONF_PEAK = "last_start_peak"
CONF_SCPT_DELAY = "scpt_delay"
CONF_RUNNING = "running"
CONF_SYSTEM_STATE = "system_state"
CONF_TOTAL_STARTS = "total_starts"
CONF_TOTAL_FAULTS = "total_faults"
CONF_LEARNED_STARTS = "learned_starts"

easystart_ns = cg.esphome_ns.namespace("easystart")
EasyStart = easystart_ns.class_("EasyStart", cg.PollingComponent, ble_client.BLEClientNode)

_BASE_SCHEMA = cv.Schema(
    {
        cv.GenerateID(): declare_id(EasyStart),
        # Estimated-power inputs, since the module reports single-leg current only.
        # Power is current * line_voltage * power_factor, defaulting to US 240 V split-phase at a power factor of 1.0.
        optional_float(CONF_LINE_VOLTAGE, 240.0): cv.positive_float,
        optional_float(CONF_POWER_FACTOR, 1.0): cv.positive_float,
        cv.Optional(CONF_CURRENT): sensor_schema(
            unit_of_measurement=UNIT_AMPERE,
            accuracy_decimals=1,
            device_class=DEVICE_CLASS_CURRENT,
            state_class=STATE_CLASS_MEASUREMENT,
        ),
        cv.Optional(CONF_POWER): sensor_schema(
            unit_of_measurement=UNIT_WATT,
            accuracy_decimals=0,
            device_class=DEVICE_CLASS_POWER,
            state_class=STATE_CLASS_MEASUREMENT,
        ),
        cv.Optional(CONF_FREQUENCY): sensor_schema(
            unit_of_measurement=UNIT_HERTZ,
            accuracy_decimals=2,
            device_class=DEVICE_CLASS_FREQUENCY,
            state_class=STATE_CLASS_MEASUREMENT,
        ),
        cv.Optional(CONF_PEAK): sensor_schema(
            unit_of_measurement=UNIT_AMPERE,
            accuracy_decimals=1,
            device_class=DEVICE_CLASS_CURRENT,
            state_class=STATE_CLASS_MEASUREMENT,
        ),
        cv.Optional(CONF_SCPT_DELAY): sensor_schema(
            unit_of_measurement=UNIT_SECOND,
            accuracy_decimals=0,
            device_class=DEVICE_CLASS_DURATION,
            state_class=STATE_CLASS_MEASUREMENT,
        ),
        cv.Optional(CONF_TOTAL_STARTS): sensor_schema(
            unit_of_measurement=UNIT_EMPTY,
            accuracy_decimals=0,
            state_class=STATE_CLASS_TOTAL_INCREASING,
        ),
        cv.Optional(CONF_TOTAL_FAULTS): sensor_schema(
            unit_of_measurement=UNIT_EMPTY,
            accuracy_decimals=0,
            state_class=STATE_CLASS_TOTAL_INCREASING,
        ),
        cv.Optional(CONF_LEARNED_STARTS): sensor_schema(
            unit_of_measurement=UNIT_EMPTY,
            accuracy_decimals=0,
            state_class=STATE_CLASS_MEASUREMENT,
        ),
        cv.Optional(CONF_RUNNING): binary_sensor_schema(
            device_class=DEVICE_CLASS_RUNNING,
        ),
        cv.Optional(CONF_SYSTEM_STATE): text_sensor_schema(),
    }
)
_INSTANCE_SCHEMA = extend(
    extend(_BASE_SCHEMA, polling_component_schema("2s")),
    ble_client.BLE_CLIENT_SCHEMA,
)

# Allow one instance (mapping) or several (list) - one per EasyStart module.
CONFIG_SCHEMA = ensure_list(_INSTANCE_SCHEMA)


async def to_code(config: list[Config]) -> None:
    for conf in config:
        await _instance_to_code(conf)


async def _instance_to_code(config: Config) -> None:
    var = cg.new_Pvariable(config[CONF_ID])
    await register_component(var, config)
    await register_ble_node(var, config)

    cg.add(var.set_line_voltage(config[CONF_LINE_VOLTAGE]))
    cg.add(var.set_power_factor(config[CONF_POWER_FACTOR]))

    if CONF_CURRENT in config:
        cg.add(var.set_current_sensor(await new_sensor(config[CONF_CURRENT])))
    if CONF_POWER in config:
        cg.add(var.set_power_sensor(await new_sensor(config[CONF_POWER])))
    if CONF_FREQUENCY in config:
        cg.add(var.set_frequency_sensor(await new_sensor(config[CONF_FREQUENCY])))
    if CONF_PEAK in config:
        cg.add(var.set_peak_sensor(await new_sensor(config[CONF_PEAK])))
    if CONF_SCPT_DELAY in config:
        cg.add(var.set_scpt_sensor(await new_sensor(config[CONF_SCPT_DELAY])))
    if CONF_TOTAL_STARTS in config:
        cg.add(var.set_total_starts_sensor(await new_sensor(config[CONF_TOTAL_STARTS])))
    if CONF_TOTAL_FAULTS in config:
        cg.add(var.set_total_faults_sensor(await new_sensor(config[CONF_TOTAL_FAULTS])))
    if CONF_LEARNED_STARTS in config:
        cg.add(var.set_learned_starts_sensor(await new_sensor(config[CONF_LEARNED_STARTS])))
    if CONF_RUNNING in config:
        cg.add(var.set_running_sensor(await new_binary_sensor(config[CONF_RUNNING])))
    if CONF_SYSTEM_STATE in config:
        cg.add(var.set_state_text_sensor(await new_text_sensor(config[CONF_SYSTEM_STATE])))
