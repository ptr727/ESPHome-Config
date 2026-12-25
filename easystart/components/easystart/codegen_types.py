"""Typed bindings for the esphome codegen calls that esphome leaves partially typed.

Each name binds or forwards to the esphome object itself, so the generated code is unchanged.
"""

from collections.abc import Awaitable, Callable
from typing import Any, Protocol, cast

import esphome.codegen as cg  # pyright: ignore[reportMissingTypeStubs]  # esphome ships no py.typed
import esphome.config_validation as cv  # pyright: ignore[reportMissingTypeStubs]  # esphome ships no py.typed
from esphome.components import (  # pyright: ignore[reportMissingTypeStubs]  # esphome ships no py.typed
    binary_sensor,
    ble_client,
    sensor,
    text_sensor,
)

Config = dict[str, Any]
Validator = Callable[[object], object]


# A cast binds each schema factory, since pyright rejects assigning its UNDEFINED defaults to a declared type.
class SensorSchema(Protocol):
    def __call__(
        self,
        *,
        unit_of_measurement: str,
        accuracy_decimals: int,
        state_class: str,
        device_class: str = ...,
    ) -> cv.Schema: ...


class BinarySensorSchema(Protocol):
    def __call__(self, *, device_class: str) -> cv.Schema: ...


declare_id: Callable[[cg.MockObj], Validator] = cv.declare_id  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]  # esphome leaves the parameter untyped
ensure_list: Callable[[cv.Schema], Validator] = cv.ensure_list  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]  # esphome leaves the parameters untyped
polling_component_schema: Callable[[str], object] = cv.polling_component_schema  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]  # esphome leaves the parameter untyped
sensor_schema = cast("SensorSchema", sensor.sensor_schema)  # pyright: ignore[reportUnknownMemberType]  # esphome annotates filters as a bare list
binary_sensor_schema = cast("BinarySensorSchema", binary_sensor.binary_sensor_schema)  # pyright: ignore[reportUnknownMemberType]  # esphome annotates filters as a bare list
text_sensor_schema = cast("Callable[[], cv.Schema]", text_sensor.text_sensor_schema)  # pyright: ignore[reportUnknownMemberType]  # esphome annotates filters as a bare list
register_component: Callable[[cg.MockObj, Config], Awaitable[object]] = cg.register_component  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]  # esphome leaves the parameters untyped
register_ble_node: Callable[[cg.MockObj, Config], Awaitable[None]] = ble_client.register_ble_node  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]  # esphome leaves the parameters untyped
new_sensor: Callable[[Config], Awaitable[cg.MockObj]] = sensor.new_sensor  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]  # esphome leaves the parameters untyped
new_binary_sensor: Callable[[Config], Awaitable[cg.MockObj]] = binary_sensor.new_binary_sensor  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]  # esphome leaves the parameters untyped
new_text_sensor: Callable[[Config], Awaitable[cg.MockObj]] = text_sensor.new_text_sensor  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]  # esphome leaves the parameters untyped


def optional_float(key: str, default: float) -> cv.Optional:
    return cv.Optional(key, default=default)  # pyright: ignore[reportArgumentType]  # esphome leaves default unannotated, so it is inferred as the UNDEFINED sentinel


def extend(schema: cv.Schema, other: object) -> cv.Schema:
    return cast("cv.Schema", schema.extend(other))  # pyright: ignore[reportUnknownMemberType]  # esphome leaves this override unannotated
