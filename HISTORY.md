# ESPHome-Config

ESPHome configuration templates and projects.

## Release History

- Version 2.5:
  - Changed the minimum ESPHome version to 2026.11.1.
  - Changed the recirculation pump and garage fan controllers to report temperature on a 0.25 C move, or within 75 seconds, instead of every 225 seconds.
  - Changed the recirculation pump and garage fan controllers to stop heating or cooling when the control probe stops reporting for 3 minutes.
  - Changed the M5Stack CoreS3 pitch and roll to report about every 60 seconds while the board is still.
  - Fixed the EasyStart component build on ESPHome 2026.11.
- Version 2.4:
  - Added M5Stack CoreS3 support, with an LVGL touch screen example device.
  - Added M5Stack GC0308 camera overlay support.
  - Added M5Stack Dial support, with an LVGL and rotary encoder example device.
  - Changed the example devices to disable the API and WiFi reboot timeouts, so a flashed one runs on a bench without Home Assistant.
  - Added a compile lint for compiler warnings in a lambda or the EasyStart component, so a warning surfaces while developing and at pull request time.
  - Added a VS Code task that compiles the open config and lists each lint finding in the Problems pane on its YAML or source line.
  - Added a pull request check that fails a compile leg on a lint finding, annotating its YAML or source line.
  - Added a pull request check that fails an example device that does not disable both reboot timeouts.
  - Fixed the float math warnings the compile lint finds in the templates and the EasyStart component.
- Version 2.3:
  - Changed OTA to encryption only, using the API key, so only the upgrade bridge build still needs the `ota_password` secret.
  - Fixed the compile warnings the templates and the EasyStart component can address.
- Version 2.2:
  - Added Heltec WiFi LoRa 32 V4-R8 support.
  - Added Heltec L76K GNSS module support.
- Version 2.1:
  - Updated to use ESPHome's [CH390 ethernet controller][esphome-blog-ch390-link] after my [PR][esphome-pr-18226-link] landed.
  - Updated deprecated `rgb_order` to `channel_colors`.
  - Added ESPHome `min_version` to templates (required to use `CH390` and `channel_colors`).
- Version 2.0:
  - Refactored the layout to be fleet conformant.
  - Added Elecrow ThinkNode M7 support.
  - Added CH390 ethernet controller support (ESPHome [PR][esphome-pr-18226-link] submitted).
  - Added Micro-Air EasyStart support.
  - Added Apollo's PLT-1B support.
  - Added Unexpected Maker ProS3D support.
  - Added SmartHomeShop CeilSense support.
  - Added Waveshare ESP32-S3-ETH support.
  - Added RGB LED status support for ethernet controllers.

<!-- External -->

[esphome-blog-ch390-link]: https://esphome.io/blog/2026/08/19/esphome-2026-8/#new-hardware-support
[esphome-pr-18226-link]: https://github.com/esphome/esphome/pull/18226
