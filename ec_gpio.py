#!/usr/bin/env python3
"""Experimental script"""

import os, sys
from zpui_lib.libs.hw import beepy as beepy_lib

beepy_lib.set_device("snowdive") # just in case

"""
fw v8.0:
#define PIN_GPIOEXP0 PIN_ESP_EN
#define PIN_GPIOEXP1 PIN_ESP_PWR
#define PIN_GPIOEXP2 PIN_ESP_BOOT
#define PIN_GPIOEXP3 PIN_MODEM_PWR_EN
#define PIN_GPIOEXP4 PIN_MODEM_IO_PWRKEY
#define PIN_GPIOEXP5 PIN_MODEM_IO_RST
#define PIN_GPIOEXP6 PIN_MODEM_IO_BOOTCFG
#define PIN_GPIOEXP7 PIN_USBC_OUT_EN
"""

fw80_pins = [
  "esp_en",
  "esp_pwr",
  "esp_boot",
  "modem_pwr",
  "modem_pwrkey",
  "modem_rst",
  "modem_bootcfg",
  "usbc_out_en",
]

assert(len(fw80_pins) <= 8) # checking that editing the list in the script doesn't accidentally break it

with open(os.path.join(beepy_lib.beepy_dir, "fw_version"), 'r') as f:
    fw_version = f.read().strip()

if fw_version == "8.0":
    pins = fw80_pins
else:
    print(f"Unknown firmware version {fw_version}!")
    sys.exit(1)

assert "gpio" in beepy_lib.get_capabilities(), "gpio sysfs files unavailable, update driver!"

if len(sys.argv) == 1:
    print(f"Pins available on firmware {fw_version}:\n")
    for i, pin in enumerate(pins):
        print(f"- {pin} ({i})")
    sys.exit(1)

pin = sys.argv[1].lower().replace("-", "_")
assert pin in pins, f"Pin {pin} not recognized on firmware {fw_version}!"
pin_num = pins.index(pin)

state = sys.argv[2]
assert state in ["0", "1", "in"], f"State should be either 0 or 1 or 'in', not {state}!"
state = int(state)

# now, read pin dir, check that it's set to output. read-modify-write

# read
with open(os.path.join(beepy_lib.beepy_dir, "gpio_dir"), 'r') as f:
    gpio_dir = int(f.read().strip())

pin_bit = 1 << pin_num
is_input = pin_bit & gpio_dir
if is_input or state == "in":
    # modify, write
    if state == "in":
        gpio_dir |= pin_bit
    else:
        gpio_dir &= (~pin_bit & 0xff)
    with open(os.path.join(beepy_lib.beepy_dir, "gpio_dir"), 'w') as f:
        f.write(str(gpio_dir))

if state == "in": # we are done
    sys.exit(0)

# actual pin value now

with open(os.path.join(beepy_lib.beepy_dir, "gpio_value"), 'r') as f:
    gpio_value = int(f.read().strip())

if state:
    gpio_value |= pin_bit
else:
    gpio_value &= (~pin_bit & 0xff)


with open(os.path.join(beepy_lib.beepy_dir, "gpio_value"), 'w') as f:
    f.write(str(gpio_value))
