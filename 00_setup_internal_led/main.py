from time import sleep

from machine import Pin

sleep(1)

led_internal = Pin("LED", 1)

while True:
    led_internal.toggle()
    sleep(.5)

   