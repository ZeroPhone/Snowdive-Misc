# Assorted Snowdive files

## EC GPIO control script

When using a Snowdive palmtop configuration, the I2C GPIOs are managed by the EC. Up to 8 GPIOs can be exposed to userspace, depending on firmware version.
The `ec_gpio.py` utility provides a quick&dirty way to control them, up until the beepy-kbd driver gains an ability to create a `gpiochip` for those GPIOs instead.
This is mostly useful for modem and ESP32 tinkering.

Run it like this:

- `sudo ./ec_gpio.py esp_pwr_en 0`
- `sudo ./ec_gpio.py modem_pwrkey 0`
- `sudo ./ec_gpio.py modem_pwr in` (sets pin to input mode)

Available GPIO list depends on your firmware version. Run `./ec_gpio.py` to see available GPIOs.

## eg25-manager enablement files

An experimental eg25-manager file is available to manage the A7682E modem.

```bash
cp raspberrypi,model-zero-2-w.toml /usr/local/share/eg25-manager/
```

Rename your file when not running on a Raspberry Pi 2W, matching one of the (null-separated) entries in `cat /proc/device-tree/compatible`. Run `strace eg25-manager` to see which specific files it's looking for.
