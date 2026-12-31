# ESPHome-Config <!-- omit from toc -->

ESPHome configuration templates and projects.

## Build and Distribution <!-- omit from toc -->

- **Source Code**: [GitHub][github-link] for source, issues, and CI/CD pipelines.
- **Versioned Releases**: [GitHub Releases][releases-link] for version-tagged source archives.

### Build Status <!-- omit from toc -->

[![Release Build][release-build-shield]][actions-link]\
[![Last Commit][last-commit-shield]][commits-link]\
[![Coverage][coverage-shield]][coverage-link]

### Releases <!-- omit from toc -->

Releases ship on demand.

[![GitHub Release][github-release-shield]][releases-link]\
[![GitHub Pre-Release][github-prerelease-shield]][releases-link]

### Release Notes <!-- omit from toc -->

**Version 2.5**:

- Changed the minimum ESPHome version to 2026.11.1.
- Changed the recirculation pump and garage fan controllers to report temperature on a 0.25 C move, or within 75 seconds.
- Changed the recirculation pump and garage fan controllers to stop heating or cooling after 3 minutes without a published reading.
- Changed the M5Stack CoreS3 pitch and roll to report about every 60 seconds while the board is still.
- Fixed the EasyStart component build on ESPHome 2026.11.

See [Release History][history] for complete release notes and older versions.

## Table of Contents <!-- omit from toc -->

- [Overview](#overview)
- [Templates](#templates)
  - [Device Templates](#device-templates)
  - [Utility Templates](#utility-templates)
  - [Board and Component Helpers](#board-and-component-helpers)
- [Devices](#devices)
- [Usage](#usage)
- [Questions or Issues](#questions-or-issues)
- [Debugging](#debugging)
- [3rd Party Tools](#3rd-party-tools)
- [License](#license)

## Overview

A collection of ESPHome hardware templates and projects I use in my home automation setup.

## Templates

A [collection][templates] of utility and device-specific configuration templates.

Note that for devices with native ESPHome factory firmware, I opt to strip out the generic project and [Improv][improv-wifi-link] configuration in favor of a custom configuration specific to my environment. This also cuts down on resource utilization by removing unused features.

Every device template is composed by an example configuration in [test][test]. CI compiles each one against the current ESPHome release, so a published template is known to build. That release is also written into [`min-version.yaml`][min-version], which every device template reaches. Composing a template on an older ESPHome therefore stops at validation rather than at a missing component. The examples also serve as usage samples, composing each board template and any overlay for it with a local `!include`.

Every template also opens with an `External usage:` comment block showing how to compose it from outside this repository as a remote `github://` package, along with whatever that particular template needs from the including config. Relative includes resolve inside the fetched package, and `!secret` falls back to a `secrets.yaml` beside the including config, so an adopter supplies their own secrets under the names in [`secrets._yaml`][secrets-example].

### Device Templates

#### Ayococr X5P WiFi Plug

- [Template][aoycocr-x5p] for the [Ayococr X5P][amazon-dp-b07r6ct3g7-link] US 120V AC WiFi wall plug.
- See blog [post][blog-tuya-to-esphome-link] for firmware conversion details.

#### EFUN SH331 WiFi Power Monitoring Plug

- [Template][efun-sh331] for the [EFUN SH331W][efun-sh331w-link] US 120V AC WiFi power monitoring wall plug.
- See blog [post][blog-tuya-to-esphome-link] for firmware conversion details.
- Note: No longer listed on Amazon.

#### Sonoff TH10/TH16 WiFi Relay

- [Template][sonoff-th10] for the [Sonoff TH10][amazon-sonoff-temperature-monitoring-assistant-ds18b20-dp-link] and [Sonoff TH16][amazon-sonoff-temperature-humidity-monitoring-assistant-dp-link] WiFi relay.
- Follow the Tasmota [guide][tasmota-sonoff-th-link] for flashing instructions.
- Note: Sonoff TH10 and TH16 have been replaced by the [SONOFF TH Origin][itead-product-sonoff-th-link], see the [Tasmota Templates][templates-sonoff-thr316-link] for pin layouts.

#### Sonoff S31 WiFi Power Monitoring Plug

- [Template][sonoff-s31] for the [Sonoff S31][amazon-sonoff-monitoring-certified-assistant-supporting-dp-link] US 120V AC WiFi power monitoring wall plug.
- Follow the Tasmota [guide][tasmota-sonoff-s31-link] for flashing instructions.

#### NORVI-ENET-AE06-R DIN Controller

- [Template][norvi-enet-ae06-r] for the [NORVI-ENET-AE06-R][shop-products-norvi-enet-ae06-r-link] or [SensOper SC-EN-I6-RO4][sensoper-shop-sc-en-i6-ro4-link] ESP32 DIN form factor controllers.
- Flash over USB.
- The SSD1306 OLED is left to the device, which adds its own font and display, as the [example device][test-norvi-enet-ae06-r] shows.
- Note:
  - Norvi devices are sold under the [SensOper Controls][sensoper-link] brand in the US and available at the [SensOper store][sensoper-shop-link].
  - Norvi branded devices can be shipped to the US from the Sri Lanka based [Norvi store][shop-link], or the Germany based [CarTFT store][cartft-link].
  - Norvi addressed PSU interference and drifting ADC issues through a design change (May 2024 date code), see the [notes][norvi-enet-ae06-r] section in YML for details.
  - There is an ongoing issue where enabling output on GPIO15 turns the status LEDs on and could interfere with input sensors, see the [notes][norvi-enet-ae06-r] section in YML for details.

#### RocketController ASTRA DIN Controller

- [Template][rocket-astra] for the [RocketController / RocketDyn ASTRA][rocketcontroller-link] ESP32 DIN form factor controllers.
- Follow the RocketController [guide][rocketcontroller-docs-esphome-link] for flashing instructions.

#### Kincony KC868-ASR DIN Controller

- [Template][kincony-kc868-asr] for the [Kincony KC868-ASR][kincony-esp32-sd-card-rtc-ds3231-link] ESP32 DIN form factor controllers.
- Flash over USB.

#### GL-S10 POE Ethernet Bluetooth Proxy

- [Template][gls10-bluetooth-proxy] to use the [GL-S10 IoT Gateway][gl-inet-products-gl-s10-link] as a Bluetooth proxy.
- Follow the Blakadder [guide][blakadder-gl-s10-link] for flashing instructions.
- Warning: Do not connect USB power and POE power at the same time.

#### Konnected blaQ Smart Garage Door Controller

- [Template][konnected-blaq] for the [Konnected blaQ][konnected-products-smart-garage-door-opener-blaq-myq-alternative-link] smart garage door controller.
- This is a Home Assistant friendly alternative to the Chamberlain myQ that [cut off HA access][home-assistant-blog-2023-link].
- Imports Konnected's upstream [firmware package][github-konnected-io-konnected-esphome-link] and surgically strips stock provisioning, see the [template][konnected-blaq] for details.
- Warning: on a Security+ 1.0 opener, set both `api_reboot_timeout` and `wifi_reboot_timeout` to `0s`. The controller's TX line is uncontrolled from reset until the Security+ component starts. A Security+ 1.0 opener can read that as a wall-button press and open the door. A reboot loop while Home Assistant or WiFi is unreachable repeats that window every 15 minutes. Security+ 2.0 openers ignore it.

#### Apollo PLT-1B Plant Sensor

- [Template][apollo-plt-1b] for the [Apollo PLT-1B][apolloautomation-products-plt-1-link] plant soil sensor.
- Imports Apollo's upstream [firmware package][github-apolloautomation-plt-1-link] and surgically strips the stock provisioning, see the [template][apollo-plt-1b] for details.

#### SmartHomeShop CeilSense Presence and Air Sensor

- [Template][smarthome-ceilsense] for the [SmartHomeShop CeilSense v1 Complete][ceilsense-en-link] presence sensor.
- Imports SmartHomeShop's upstream [firmware package][github-smarthomeshop-ceilsense-link] and surgically strips the stock provisioning, see the [template][smarthome-ceilsense] for details.

#### Micro-Air EasyStart Soft-Starter

- [Template][easystart-template] to attach a [Micro-Air EasyStart][microair-link] AC compressor soft-starter to a Bluetooth proxy as a `ble_client`, exposing live current, estimated power, line frequency, last-start peak, short-cycle delay, system state, running state, and start / fault / learned-start counters in Home Assistant, plus a BLE signal-strength diagnostic for the link.
- Used by [`hvac-compressor-sensor.yaml`][hvac-compressor-sensor], which sits outside next to the HVAC units and attaches both compressors.
- The reverse-engineered Bluetooth protocol, the ESPHome external component, and a live BLE monitor utility are in [easystart/][easystart], see [easystart/README.md][easystart-readme] for details.

#### Elecrow ThinkNode M7 LoRaWAN Gateway

- [Template][elecrow-thinknode-m7] for the [Elecrow ThinkNode M7][elecrow-thinknode-m7-link], an ESP32-S3 with 8MB Quad Flash and 8MB Octal PSRAM.
- Wired networking through the onboard WCH CH390 SPI Ethernet controller, using ESPHome's core `CH390` support. Includes the on-chip temperature sensor, a plain status LED since the board's LED is not individually addressable, and the user button as a raw voltage sensor.
- Flash over USB through the onboard CH343 USB-UART bridge, no external adapter needed.
- The Semtech LR1110 LoRa radio is deliberately not configured, since ESPHome has no LR11xx component and the SX126x command set does not fit.
- Neither Elecrow's product page nor its [wiki][elecrow-thinknode-m7-wiki-link] documents the Ethernet controller or a pinout, so see the [template][elecrow-thinknode-m7] header for the pin assignments established by hand.

### Utility Templates

Shared building-block includes, composed via `packages:` by the device templates and per-device configs:

- [`api.yaml`][api] configures the API with encryption and a configurable `api_reboot_timeout`.
- [`ota.yaml`][ota] configures ESPHome OTA with encryption, inheriting the API encryption key, and no password. A device on a password build from before ESPHome 2026.9.1 first takes a build from release `2.2.16`, made on 2026.9.1 through 2026.10. Building and uploading that bridge needs an `ota_password` secret, set to the device's existing OTA password.
- [`logger.yaml`][logger] configures the logger.
- [`time.yaml`][time] configures the Home Assistant time source.
- [`wifi.yaml`][wifi] configures managed WiFi credentials from secrets, with a configurable `wifi_reboot_timeout`.
- [`basic.yaml`][basic] adds a restart button plus status, uptime, and version sensors.
- [`common.yaml`][common] bundles the api, ota, logger, time, wifi, basic, debug, and min-version includes for a typical device.
- [`debug.yaml`][debug] adds the debug component and its text sensors.
- [`temperature.yaml`][temperature] adds the on-chip internal temperature sensor.
- [`ethernet-sensor.yaml`][ethernet-sensor] adds Ethernet IP and MAC info text sensors.
- [`min-version.yaml`][min-version] sets the ESPHome `min_version` floor, the single place that version is written.
- [`secrets.yaml`][secrets] re-exports the root `secrets.yaml` so templates can resolve secrets.

### Board and Component Helpers

#### RGB LED Status Component

- [Template][rgb-led-status] for boards that have an addressable RGB LED but no plain status LED.
- Serves as the [Status LED][esphome-components-status-led-link] component equivalent.
- Drives the LED from boot, network, and API state: green for a connected API client, white for a network link with no client, yellow for booted with no link, red for still booting.
- Interface agnostic, it reads ESPHome's own [network helper][github-esphome-network-util-link] rather than binding to WiFi, so it works on a WiFi board, an Ethernet board, or one carrying both.
- A consumer can claim the LED itself with `script.execute` on `led_working_status` (red, green, blue, effect) or `led_feedback_blink` (red, green, blue, count).
- Needs only the `rgb_led_pin` substitution, so besides a local `!include` it also composes as a remote package from `github://ptr727/ESPHome-Config/templates/rgb-led-status.yaml@main`.
- Contributes an `api` block of its own, carrying the triggers that drive the connected color. A config composing it without [`api.yaml`][api] or an equivalent still enables the API server, and without an `encryption` key that server is unencrypted, so supply one.

#### MAX17048 Battery Fuel Gauge

- [Template][max17048] for boards carrying the [MAX17048][analog-max17048-link] I2C fuel gauge, shared by the ProS3D and the Adafruit Feather. It needs only an `i2c` bus from the including board.
- Exposes battery voltage, charge level, and discharge rate, plus a `Battery Gauge Reset` button.
- The gauge fits its charge model once, at its own power-on, and it is powered from the cell rather than from the ESP32. A cell attached after boot is therefore measured against a stale model, and neither a reboot nor an OTA re-fits it. The button issues the QuickStart command that does, and it should be pressed with the cell resting, since a charging voltage biases the fit high.
- A mains-powered device with no cell fitted can drop the gauge entirely, see the header of the [template][max17048].

#### Espressif ESP32-S3-DevKitC-1 Devkit

- [Template][esp32-s3-devkitc] for the [ESP32-S3-DevKitC-1][espressif-esp32-s3-devkitc-link] and clone boards.
- Includes the on-chip temperature sensor and the RGB LED as status LED.
- The default [`esp32-s3-devkitc-1`][platformio-esp32-s3-devkitc-link] board is the `ESP32-S3-WROOM-1-N8`, 8MB Quad Flash and no PSRAM.
- Compose the devkit template with the board definition matching the fitted module:
  - [ESP32-S3-WROOM-1-N16R8][esp32-s3-wroom-1-n16r8]: 16MB Quad Flash, 8MB Octal PSRAM, 3.3V.
  - [ESP32-S3-WROOM-2-N16R8V][esp32-s3-wroom-2-n16r8v]: 16MB Octal Flash, 8MB Octal PSRAM, 1.8V.
  - [ESP32-S3-WROOM-2-N32R8V][esp32-s3-wroom-2-n32r8v]: 32MB Octal Flash, 8MB Octal PSRAM, 1.8V.
- Note:
  - The RGB LED moved from GPIO48 to GPIO38 at board revision v1.1, override the `rgb_led_pin` substitution if the LED stays dark.
  - WROOM-1 and WROOM-1U modules differ only in PCB antenna versus IPEX connector, and are identical to program.
  - See the OTA and Octal flash mode notes in [esp32-s3-wroom-2-n32r8v.yaml][esp32-s3-wroom-2-n32r8v] before choosing a 32MB module.

#### WEMOS LOLIN32 Lite Devkit

- [Template][wemos-lolin32-lite] for the [WEMOS LOLIN32 Lite][web-web-20191002041532-link] and clone boards.
- Includes the LED as status LED.

#### Adafruit ESP32-S3 Feather Devkit

- [Template][adafruit-esp32-s3-feather] for the [Adafruit ESP32-S3 Feather][adafruit-product-5323-link] board.
- Includes the on-chip temperature sensor and the RGB LED as status LED.
- Includes the [MAX17048 fuel gauge helper][max17048].

#### Unexpected Maker ProS3D Devkit

- [Template][unexpectedmaker-pros3d] for the [Unexpected Maker ProS3D][unexpectedmaker-pros3d-link] board.
- Includes the on-chip temperature sensor and the RGB LED as status LED.
- Includes the [MAX17048 fuel gauge helper][max17048] and a USB power presence sensor.
- Optional substitutions:
  - `external_antenna_restore_mode`: `ALWAYS_OFF` selects the onboard PCB antenna, `ALWAYS_ON` selects the u.FL connector.
  - `ldo2_power_restore_mode`: `ALWAYS_ON` powers the `3V3_2` rail, which feeds the RGB LED and the `3V3_2` header pin, `ALWAYS_OFF` leaves both off.
  - `rgb_led_pin`: `GPIO18` is the on-board RGB LED, override it where a board revision wires it elsewhere.

#### Waveshare ESP32-S3-ETH Devkit

- [Template][waveshare-esp32-s3-eth] for the [Waveshare ESP32-S3-ETH][waveshare-esp32-s3-eth-link] board, an ESP32-S3R8 with 16MB Quad Flash and 8MB Octal PSRAM.
- Wired networking through the onboard [W5500][waveshare-esp32-s3-eth-wiki-link] SPI Ethernet controller, with an optional IEEE 802.3af PoE module that claims no GPIO.
- Includes the on-chip temperature sensor and the RGB LED as status LED.
- Configures `ethernet` rather than `wifi`. The two [cannot be used together][esphome-components-ethernet-link], so this template composes the `api` / `basic` / `debug` / `logger` / `ota` / `time` includes directly instead of [`common.yaml`][common], which carries [`wifi.yaml`][wifi].
- Sets no `domain`, so the device is reachable only by whatever address DHCP registered for it.
- Flash over USB-C. The port is the chip's native USB with no UART bridge, so no adapter and no case opening is needed for the first flash or a later bootloader refresh.
- The onboard ceramic antenna is selected by a resistor, and reaching the IPEX Gen 1 connector means moving it. There is no antenna select GPIO, so this is a soldering change rather than a config one.
- An optional [camera overlay][waveshare-esp32-s3-eth-camera] configures the DVP interface for a fitted OV2640 module, composed as a second `packages:` entry on top of this template. It sets `power_down_pin: GPIO8`, which the board wires to the module's power down input and without which the camera does not initialize.
  - Optional substitutions:
    - `camera_resolution`: `SVGA` (800x600) by default. The OV2640 tops out at `UXGA` (1600x1200), and the larger sizes in the ESPHome list need a larger sensor such as the OV5640.
- The TF card slot is documented in the [template][waveshare-esp32-s3-eth] header but deliberately not configured, since ESPHome has no SD card component, tracked as [feature request 513][github-esphome-feature-requests-513-link].

#### Heltec WiFi LoRa 32 V4-R8 Devkit

- [Template][heltec-wifi-lora32-v4-r8] for the [Heltec WiFi LoRa 32 V4-R8][heltec-project-wifi-lora-32-v4-link] board, an ESP32-S3R8 with 16MB Quad Flash, 8MB Octal PSRAM, and a Semtech SX1262 LoRa radio.
- Includes the on-chip temperature sensor, the white LED as status LED, the user button, a battery voltage sensor, and a switch for each of the two software-controlled power rails.
- Flash over USB-C. The port is the chip's native USB with no UART bridge, so no adapter is needed.
- The octal PSRAM claims GPIO33 through GPIO37, so three pins moved from the plain V4 and the V4.3. Two more were dropped outright, a wiring change a quad part would not restore. A V4 pinout does not describe this board, see the [template][heltec-wifi-lora32-v4-r8] header for the full map, the optional substitutions, and the I2C and power rail ordering a composing config has to respect.
- The onboard SSD1306 OLED and the SX1262 radio are documented in the [template][heltec-wifi-lora32-v4-r8] header rather than configured. The display is left to the device, which picks its own font and layout, as the [example device][test-heltec-wifi-lora32-v4-r8] shows. ESPHome's [SX126x][esphome-components-sx126x-link] component reaches an RF switch only through the radio's own DIO2. This board wires its KCT8103L front-end to three ESP32 pins instead, one of which flips the transmit and receive path per packet.
- Note: USB and OTA flashing, WiFi, the OLED, both rails, the GNSS UART and the battery ADC are confirmed on hardware. The user button is not, and the radio and front-end pins are documented rather than claimed.
- Note: the status LED is dark when healthy and blinks on a warning or error, the ESPHome default. That is the reverse of the [GL-S10][gls10-bluetooth-proxy] and [ThinkNode M7][elecrow-thinknode-m7] convention. It blinks through a `status_led` light on a PWM output, at `status_led_brightness`, 50% by default. An override extends `status_led_light` rather than declaring a `status_led` block.
- An optional [L76K GNSS overlay][heltec-l76k-gnss] configures the [Heltec L76K][heltec-project-l76-gnss-module-link] module that plugs into the board's GNSS header, composed as a second `packages:` entry on top of this template. It adds position, speed, course, satellite count and HDOP sensors, a GPS time source beside the Home Assistant one, and buttons for the handful of writes worth making, since ESPHome's [GPS][esphome-components-gps-link] component only reads NMEA and sends the module nothing.
  - The module is a Quectel L76K on a CASIC chipset, so it speaks PCAS sentences rather than u-blox UBX or MediaTek PMTK. Its substitutions, and the pin direction trap that swaps the UART pair if MeshCore's macros are read literally, are in the [overlay][heltec-l76k-gnss] header.
  - Note: the overlay is untested against an actual fix, because the bench unit had no sky view. The link, the direction and the protocol are confirmed.

#### M5Stack CoreS3 Devkit

- [Template][m5stack-cores3] for the [M5Stack CoreS3][m5stack-shop-cores3-link], an ESP32-S3 with 16MB Quad Flash, 8MB Quad PSRAM, a 320x240 capacitive touch display, and an AXP2101 power management IC. The [CoreS3 docs][m5stack-docs-cores3-link] carry the pin map the template header repeats.
- Includes the display, the touchscreen, and the backlight as a dimmable light.
- Includes the RTC written through from Home Assistant time, the ambient light and proximity sensor, and pitch and roll from the IMU.
- Includes the microphone and speaker on a shared I2S bus, and the battery sensors.
- Includes switches for the 5V boost, the bus 5V output, and USB OTG power.
- Optional substitutions:
  - `backlight_brightness`: `80%` by default, the level the backlight turns on at during boot.
  - `bus_power_restore_mode`: `ALWAYS_OFF` by default, and `ALWAYS_ON` feeds 5V out to the M5-Bus and the Grove ports.
  - `mic_gain`: `36dB` by default, the ES7210 microphone gain M5Stack's own configuration uses.
- Flash over USB-C. The port is the chip's native USB with no UART bridge, so no adapter is needed.
- The display and touch drivers live in the template, because their resets sit on the AW9523B expander and the backlight on an AXP2101 rail. The display carries no lambda, so a device draws on it with [LVGL][esphome-components-lvgl-link], as the [example device][test-m5stack-cores3] does with a tabbed touch interface.
- ESPHome core has no AXP2101, AW9523B, or AW88298 driver, so the template pulls those from [M5Stack's own components][github-m5stack-esphome-yaml-link], pinned to a commit.
- Note: units built from August 2026 carry an ILI9342E panel controller rather than the ILI9342C. The bench unit draws correctly on the ILI9342C init, and an ILI9342E unit is untested.
- Note: the microSD slot is documented rather than configured. ESPHome core has no SD card component, and the one external SPI component opens its own bus, which collides with the display.
- An optional [camera overlay][m5stack-cores3-camera] configures the GC0308 camera, composed as a second `packages:` entry. The board template holds the camera in reset without it.
  - Optional substitutions:
    - `camera_clock_pin`: `GPIO10` by default, a spare M5-Bus pin for the clock ESPHome requires although the camera clocks itself. Move it where a module uses `GPIO10`.
  - Note: the camera's pixel clock is GPIO45, the pin the ESP32-S3 reads at reset to pick its flash voltage. A reset taken while the camera streams can leave the board looping in its bootloader until it is power cycled. The overlay holds the camera in reset on every orderly shutdown, which covers OTA, restart, and API reboots. Turn the `Camera Enable` switch off before flashing over USB, since the reset after a USB flash is not an orderly one. Turning it back on resets the sensor's registers, so restart afterwards.

#### M5Stack Dial

- [Template][m5stack-dial] for the [M5Stack Dial][m5stack-shop-dial-link], an ESP32-S3 StampS3 with 8MB Quad Flash and no PSRAM. It carries a 240x240 round capacitive touch display, a rotary encoder, an RFID reader, and a passive buzzer. The [Dial docs][m5stack-docs-dial-link] carry the pin map the template header repeats.
- Includes the display, the touchscreen, and the backlight as a dimmable light.
- Includes the encoder as a step count, the front button that pressing the screen down operates, and the StampS3 BOOT button.
- Includes the RTC written through from Home Assistant time.
- Includes the RFID reader, which fires a Home Assistant tag event on each scan and holds the UID as text while the tag is present.
- Includes the buzzer as a PWM output, and the StampS3 RGB LED through the [RGB LED status][rgb-led-status] package.
- Includes a Power Off button, which releases the power hold pin and turns off a board running on its battery.
- Optional substitutions:
  - `backlight_brightness`: `80%` by default, the level the backlight turns on at during boot.
  - `rgb_led_pin`: `GPIO21` by default, the StampS3 RGB LED.
- Flash over USB-C. The port is the chip's native USB with no UART bridge, so no adapter is needed.
- The display carries no lambda, so a device draws on it with [LVGL][esphome-components-lvgl-link], as the [example device][test-m5stack-dial] does. There the encoder changes page and the front button plays a beep.
- Note: a V1 unit confirms USB and OTA flashing, the display, touch, the backlight, the encoder, the front button, the buzzer, and the RTC write. Reading an RFID tag, the power hold on battery, the BOOT button, and the RGB LED are untested. So is a V1.1 on the StampS3A.
- Note: the battery level is not sensed, because no ADC pin reaches the battery.

## Devices

My deployed devices use the templates and helpers, and are documented in [DEVICES.md][devices].

## Usage

- The standard [ESPHome][docker-hub-esphome-link] container does not support running as non-root. For non-root operation, deploy a container image that supports it.
- Set directory permissions, replacing `nonroot:users` with the user and group the container runs as:
  - `sudo chown -R nonroot:users <esphome-data-dir>`
  - `sudo chmod -R ug=rwx,o=rx <esphome-data-dir>`
- Clone Git repository in ESPHome config folder, or copy files.
  - `cd <esphome-data-dir>/config`
  - `git clone -b main https://github.com/ptr727/ESPHome-Config .`, or `-b develop` to track changes before they are promoted to `main`.
- Deploy `secrets.yaml`, use `secrets._yaml` as a template for required secrets.
- In VSCode open remote SSH workspace on the docker host, and open the workspace from config directory.

## Questions or Issues

- For general ESPHome support visit the [ESPHome Discord `#general-support`][discord-dbwxp5r3-link].
- This repository takes bug reports only. File an [issue][issues-link] for a bug in a [template][templates] or one of my projects.
- See [`CONTRIBUTING.md`][contributing] for what a report needs.

## Debugging

Building, flashing, and debugging a device outside the live ESPHome instance is documented in [OPERATIONS.md][operations-debugging]: VSCode setup, the devcontainer, Windows, Windows WSL, and PlatformIO. The framework and platform version notes are in [the same file][operations-framework-and-platform-versions].

## 3rd Party Tools

The third-party tools, libraries, and actions this project depends on.

- [actionlint][actionlint-link]: GitHub Actions workflow linter.
- [Android Debug Bridge][android-debug-bridge-link]: Android device command-line tool.
- [Bleak][bleak-link]: Bluetooth Low Energy library for Python.
- [Clang-Format][clang-format-link]: C and C++ code formatter.
- [Codecov][codecov-link]: Coverage reporting service.
- [CodeRabbit][coderabbit-link]: AI code review service.
- [cspell][cspell-link]: Spell checker.
- [Docker][docker-link]: Container build and runtime platform.
- [editorconfig-checker][editorconfig-checker-link]: Line-ending and whitespace linter.
- [ESPHome][esphome-link]: Firmware framework for ESP microcontrollers.
- [GitHub Actions][github-actions-link]: CI and automation runner.
- [GitHub Copilot][github-copilot-link]: AI coding assistant and code reviewer.
- [GitHub Dependabot][github-dependabot-link]: Dependency update bot.
- [jq][jq-link]: JSON processor.
- [markdownlint-cli2][markdownlint-cli2-link]: Markdown linter.
- [Nerdbank.GitVersioning][nerdbank-gitversioning-link]: Version computation from git height.
- [pre-commit][pre-commit-link]: Git hook manager.
- [pyright][pyright-link]: Static type checker for Python.
- [pytest][pytest-link]: Test framework for Python.
- [pytest-cov][pytest-cov-link]: Coverage plugin for pytest.
- [PyYAML][pyyaml-link]: YAML parser for Python.
- [Qodo][qodo-link]: AI code review service.
- [ruff][ruff-link]: Python linter and formatter.
- [ShellCheck][shellcheck-link]: Shell script linter.
- [shfmt][shfmt-link]: Shell script formatter.
- [uv][uv-link]: Python package and project manager.

## License

Licensed under the MIT License. See [LICENSE][license] for details.

[![License][license-shield]][license]

<!-- Shields -->

[coverage-shield]: https://img.shields.io/codecov/c/github/ptr727/ESPHome-Config/main?logo=codecov&label=Coverage
[github-prerelease-shield]: https://img.shields.io/github/v/release/ptr727/ESPHome-Config?include_prereleases&filter=*-g*&label=pre-release
[github-release-shield]: https://img.shields.io/github/v/release/ptr727/ESPHome-Config?label=release
[last-commit-shield]: https://img.shields.io/github/last-commit/ptr727/ESPHome-Config?label=last%20commit
[license-shield]: https://img.shields.io/github/license/ptr727/ESPHome-Config?label=license
[release-build-shield]: https://img.shields.io/github/actions/workflow/status/ptr727/ESPHome-Config/publish-release.yml?branch=main&label=Release%20Build

<!-- Distribution -->

[actions-link]: https://github.com/ptr727/ESPHome-Config/actions
[commits-link]: https://github.com/ptr727/ESPHome-Config/commits
[github-link]: https://github.com/ptr727/ESPHome-Config
[issues-link]: https://github.com/ptr727/ESPHome-Config/issues
[releases-link]: https://github.com/ptr727/ESPHome-Config/releases

<!-- Repo -->

[adafruit-esp32-s3-feather]: ./templates/adafruit-esp32-s3-feather.yaml
[aoycocr-x5p]: ./templates/aoycocr-x5p.yaml
[api]: ./templates/api.yaml
[apollo-plt-1b]: ./templates/apollo-plt-1b.yaml
[basic]: ./templates/basic.yaml
[common]: ./templates/common.yaml
[contributing]: ./CONTRIBUTING.md
[debug]: ./templates/debug.yaml
[devices]: ./DEVICES.md
[easystart]: ./easystart/
[easystart-readme]: ./easystart/README.md
[easystart-template]: ./templates/easystart.yaml
[efun-sh331]: ./templates/efun-sh331.yaml
[elecrow-thinknode-m7]: ./templates/elecrow-thinknode-m7.yaml
[esp32-s3-devkitc]: ./templates/esp32-s3-devkitc.yaml
[esp32-s3-wroom-1-n16r8]: ./templates/esp32-s3-wroom-1-n16r8.yaml
[esp32-s3-wroom-2-n16r8v]: ./templates/esp32-s3-wroom-2-n16r8v.yaml
[esp32-s3-wroom-2-n32r8v]: ./templates/esp32-s3-wroom-2-n32r8v.yaml
[ethernet-sensor]: ./templates/ethernet-sensor.yaml
[gls10-bluetooth-proxy]: ./templates/gls10-bluetooth-proxy.yaml
[heltec-l76k-gnss]: ./templates/heltec-l76k-gnss.yaml
[heltec-wifi-lora32-v4-r8]: ./templates/heltec-wifi-lora32-v4-r8.yaml
[history]: ./HISTORY.md
[hvac-compressor-sensor]: ./hvac-compressor-sensor.yaml
[kincony-kc868-asr]: ./templates/kincony-kc868-asr.yaml
[konnected-blaq]: ./templates/konnected-blaq.yaml
[license]: ./LICENSE
[logger]: ./templates/logger.yaml
[m5stack-cores3]: ./templates/m5stack-cores3.yaml
[m5stack-cores3-camera]: ./templates/m5stack-cores3-camera.yaml
[m5stack-dial]: ./templates/m5stack-dial.yaml
[max17048]: ./templates/max17048.yaml
[min-version]: ./templates/min-version.yaml
[norvi-enet-ae06-r]: ./templates/norvi-enet-ae06-r.yaml
[operations-debugging]: ./OPERATIONS.md#debugging
[operations-framework-and-platform-versions]: ./OPERATIONS.md#framework-and-platform-versions
[ota]: ./templates/ota.yaml
[rgb-led-status]: ./templates/rgb-led-status.yaml
[rocket-astra]: ./templates/rocket-astra.yaml
[secrets]: ./templates/secrets.yaml
[secrets-example]: ./secrets._yaml
[smarthome-ceilsense]: ./templates/smarthome-ceilsense.yaml
[sonoff-s31]: ./templates/sonoff-s31.yaml
[sonoff-th10]: ./templates/sonoff-th10.yaml
[temperature]: ./templates/temperature.yaml
[templates]: ./templates/
[test]: ./test/
[test-heltec-wifi-lora32-v4-r8]: ./test/heltec-wifi-lora32-v4-r8.yaml
[test-m5stack-cores3]: ./test/m5stack-cores3.yaml
[test-m5stack-dial]: ./test/m5stack-dial.yaml
[test-norvi-enet-ae06-r]: ./test/norvi-enet-ae06-r.yaml
[time]: ./templates/time.yaml
[unexpectedmaker-pros3d]: ./templates/unexpectedmaker-pros3d.yaml
[waveshare-esp32-s3-eth]: ./templates/waveshare-esp32-s3-eth.yaml
[waveshare-esp32-s3-eth-camera]: ./templates/waveshare-esp32-s3-eth-camera.yaml
[wemos-lolin32-lite]: ./templates/wemos-lolin32-lite.yaml
[wifi]: ./templates/wifi.yaml

<!-- External -->

[actionlint-link]: https://github.com/rhysd/actionlint
[adafruit-product-5323-link]: https://www.adafruit.com/product/5323
[amazon-dp-b07r6ct3g7-link]: https://www.amazon.com/dp/B07R6CT3G7
[amazon-sonoff-monitoring-certified-assistant-supporting-dp-link]: https://www.amazon.com/Sonoff-Monitoring-Certified-Assistant-Supporting/dp/B08GKGS197
[amazon-sonoff-temperature-humidity-monitoring-assistant-dp-link]: https://www.amazon.com/Sonoff-Temperature-Humidity-Monitoring-Assistant/dp/B07TF5SYGL
[amazon-sonoff-temperature-monitoring-assistant-ds18b20-dp-link]: https://www.amazon.com/Sonoff-Temperature-Monitoring-Assistant-DS18B20/dp/B08DFQ2NP3
[analog-max17048-link]: https://www.analog.com/en/products/max17048.html
[android-debug-bridge-link]: https://developer.android.com/tools/adb
[apolloautomation-products-plt-1-link]: https://apolloautomation.com/products/plt-1
[blakadder-gl-s10-link]: https://blakadder.com/gl-s10/
[bleak-link]: https://github.com/hbldh/bleak
[blog-tuya-to-esphome-link]: https://blog.insanegenius.com/2020/09/10/tuya-to-tasmota-to-esphome/
[cartft-link]: https://www.cartft.com
[ceilsense-en-link]: https://ceilsense.nl/en/
[clang-format-link]: https://clang.llvm.org/docs/ClangFormat.html
[codecov-link]: https://about.codecov.io/
[coderabbit-link]: https://www.coderabbit.ai/
[coverage-link]: https://app.codecov.io/gh/ptr727/ESPHome-Config/tree/main
[cspell-link]: https://cspell.org
[discord-dbwxp5r3-link]: https://discord.gg/dbwxp5R3
[docker-hub-esphome-link]: https://hub.docker.com/r/esphome/esphome
[docker-link]: https://www.docker.com/
[editorconfig-checker-link]: https://github.com/editorconfig-checker/editorconfig-checker
[efun-sh331w-link]: https://www.amazon.com/gp/product/B07DCJ7TDR
[elecrow-thinknode-m7-link]: https://www.elecrow.com/thinknode-m7-wireless-communication-gateway-for-lorawan-powered-by-esp32-s3-and-lr1110.html
[elecrow-thinknode-m7-wiki-link]: https://www.elecrow.com/wiki/ThinkNode_M7_LoRaWAN_Wireless_Communication_Gateway_Support_PoE_Power.html
[esphome-components-ethernet-link]: https://esphome.io/components/ethernet/
[esphome-components-gps-link]: https://esphome.io/components/gps/
[esphome-components-lvgl-link]: https://esphome.io/components/lvgl/
[esphome-components-status-led-link]: https://esphome.io/components/status_led/
[esphome-components-sx126x-link]: https://esphome.io/components/sx126x/
[esphome-link]: https://esphome.io
[espressif-esp32-s3-devkitc-link]: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitc-1/index.html
[github-actions-link]: https://github.com/actions
[github-apolloautomation-plt-1-link]: https://github.com/ApolloAutomation/PLT-1/blob/main/Integrations/ESPHome/PLT-1B.yaml
[github-copilot-link]: https://github.com/features/copilot
[github-dependabot-link]: https://github.com/dependabot
[github-esphome-feature-requests-513-link]: https://github.com/esphome/feature-requests/issues/513
[github-esphome-network-util-link]: https://github.com/esphome/esphome/blob/dev/esphome/components/network/util.h
[github-konnected-io-konnected-esphome-link]: https://github.com/konnected-io/konnected-esphome/blob/master/garage-door-GDOv2-Q.yaml
[github-m5stack-esphome-yaml-link]: https://github.com/m5stack/esphome-yaml
[github-smarthomeshop-ceilsense-link]: https://github.com/smarthomeshop/ceilsense/blob/main/ceilsense-v1/ceilsense-complete-wifi-ld2412.yaml
[gl-inet-products-gl-s10-link]: https://www.gl-inet.com/products/gl-s10/
[heltec-project-l76-gnss-module-link]: https://heltec.org/project/l76-gnss-module/
[heltec-project-wifi-lora-32-v4-link]: https://heltec.org/project/wifi-lora-32-v4/
[home-assistant-blog-2023-link]: https://www.home-assistant.io/blog/2023/11/06/removal-of-myq-integration/
[improv-wifi-link]: https://www.improv-wifi.com/
[itead-product-sonoff-th-link]: https://itead.cc/product/sonoff-th/
[jq-link]: https://jqlang.org/
[kincony-esp32-sd-card-rtc-ds3231-link]: https://www.kincony.com/esp32-sd-card-rtc-ds3231.html
[konnected-products-smart-garage-door-opener-blaq-myq-alternative-link]: https://konnected.io/products/smart-garage-door-opener-blaq-myq-alternative
[m5stack-docs-cores3-link]: https://docs.m5stack.com/en/core/CoreS3
[m5stack-docs-dial-link]: https://docs.m5stack.com/en/core/Dial
[m5stack-shop-cores3-link]: https://shop.m5stack.com/products/m5stack-cores3-esp32s3-iotdevelopment-kit
[m5stack-shop-dial-link]: https://shop.m5stack.com/products/m5stack-dial-v1-1
[markdownlint-cli2-link]: https://github.com/DavidAnson/markdownlint-cli2
[microair-link]: https://www.microair.net
[nerdbank-gitversioning-link]: https://github.com/dotnet/Nerdbank.GitVersioning
[platformio-esp32-s3-devkitc-link]: https://docs.platformio.org/en/latest/boards/espressif32/esp32-s3-devkitc-1.html
[pre-commit-link]: https://pre-commit.com/
[pyright-link]: https://github.com/microsoft/pyright
[pytest-cov-link]: https://github.com/pytest-dev/pytest-cov
[pytest-link]: https://docs.pytest.org/
[pyyaml-link]: https://pyyaml.org/
[qodo-link]: https://www.qodo.ai/
[rocketcontroller-docs-esphome-link]: https://www.rocketcontroller.com/docs/esphome
[rocketcontroller-link]: https://www.rocketcontroller.com
[ruff-link]: https://docs.astral.sh/ruff/
[sensoper-link]: https://sensoper.com/
[sensoper-shop-link]: https://sensoper.com/shop
[sensoper-shop-sc-en-i6-ro4-link]: https://sensoper.com/shop/sc-en-i6-ro4/
[shellcheck-link]: https://www.shellcheck.net/
[shfmt-link]: https://github.com/mvdan/sh
[shop-link]: https://shop.norvi.lk
[shop-products-norvi-enet-ae06-r-link]: https://shop.norvi.lk/products/norvi-enet-ae06-r
[tasmota-sonoff-s31-link]: https://tasmota.github.io/docs/devices/Sonoff-S31/
[tasmota-sonoff-th-link]: https://tasmota.github.io/docs/devices/Sonoff-TH/
[templates-sonoff-thr316-link]: https://templates.blakadder.com/sonoff_THR316.html
[unexpectedmaker-pros3d-link]: https://esp32s3.com/pros3.html
[uv-link]: https://docs.astral.sh/uv/
[waveshare-esp32-s3-eth-link]: https://www.waveshare.com/esp32-s3-eth.htm
[waveshare-esp32-s3-eth-wiki-link]: https://www.waveshare.com/wiki/ESP32-S3-ETH
[web-web-20191002041532-link]: https://web.archive.org/web/20191002041532/https://wiki.wemos.cc/products:lolin32:lolin32_lite
