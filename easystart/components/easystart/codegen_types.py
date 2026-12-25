"""Typed bindings for the esphome codegen calls that esphome leaves partially typed.

Each name binds or forwards to the esphome object itself, so the generated code is unchanged.
"""

from collections.abc import Awaitable, Callable
from typing import Any, cast

import esphome.codegen as cg  # pyright: ignore[reportMissingTypeStubs] esphome ships no py.typed
import esphome.config_validation as cv  # pyright: ignore[reportMissingTypeStubs] esphome ships no py.typed
from esphome.components import (  # pyright: ignore[reportMissingTypeStubs] esphome ships no py.typed
    binary_sensor,
    ble_client,
    sensor,
    text_sensor,
)

Config = dict[str, Any]
Validator = Callable[[object], object]

declare_id = cast("Callable[[cg.MockObj], Validator]", cv.declare_id)  # pyright: ignore[reportUnknownMemberType] esphome leaves the parameter untyped
ensure_list = cast("Callable[[cv.Schema], Validator]", cv.ensure_list)  # pyright: ignore[reportUnknownMemberType] esphome leaves the parameters untyped
polling_component_schema = cast("Callable[[str], cv.Schema]", cv.polling_component_schema)  # pyright: ignore[reportUnknownMemberType] esphome leaves the parameter untyped
sensor_schema = cast("Callable[..., cv.Schema]", sensor.sensor_schema)  # pyright: ignore[reportUnknownMemberType] esphome annotates filters as a bare list
binary_sensor_schema = cast("Callable[..., cv.Schema]", binary_sensor.binary_sensor_schema)  # pyright: ignore[reportUnknownMemberType] esphome annotates filters as a bare list
text_sensor_schema = cast("Callable[..., cv.Schema]", text_sensor.text_sensor_schema)  # pyright: ignore[reportUnknownMemberType] esphome annotates filters as a bare list
register_component = cast(
    "Callable[[cg.MockObj, Config], Awaitable[object]]",
    cg.register_component,  # pyright: ignore[reportUnknownMemberType] esphome leaves the parameters untyped
)
register_ble_node = cast(
    "Callable[[cg.MockObj, Config], Awaitable[None]]",
    ble_client.register_ble_node,  # pyright: ignore[reportUnknownMemberType] esphome leaves the parameters untyped
)
new_sensor = cast("Callable[[Config], Awaitable[cg.MockObj]]", sensor.new_sensor)  # pyright: ignore[reportUnknownMemberType] esphome leaves the parameters untyped
new_binary_sensor = cast(
    "Callable[[Config], Awaitable[cg.MockObj]]",
    binary_sensor.new_binary_sensor,  # pyright: ignore[reportUnknownMemberType] esphome leaves the parameters untyped
)
new_text_sensor = cast("Callable[[Config], Awaitable[cg.MockObj]]", text_sensor.new_text_sensor)  # pyright: ignore[reportUnknownMemberType] esphome leaves the parameters untyped


def optional_float(key: str, default: float) -> cv.Optional:
    return cv.Optional(key, default=default)  # pyright: ignore[reportArgumentType] esphome annotates default as its Undefined sentinel only


def extend(schema: cv.Schema, other: object) -> cv.Schema:
    return cast("cv.Schema", schema.extend(other))  # pyright: ignore[reportUnknownMemberType] esphome leaves the overload partially typed
