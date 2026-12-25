# 板上 LED 閃爍（MicroPython）

import time

from machine import Pin

LED_PIN = 25  # 板上 LED 的腳位；不亮時請對照板子背面絲印或賣場商品圖修改

led = Pin(LED_PIN, Pin.OUT)

while True:
    led.toggle()
    time.sleep(0.5)
