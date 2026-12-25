# 用晶片內建的溫度感測器偵測手指（MicroPython）
# 開機時記下目前溫度，之後用手指按住晶片，溫度升高超過 RISE 度就亮燈。

import time

from machine import ADC, Pin

LED_PIN = 25  # 板上 LED 的腳位；不亮時請對照板子背面絲印或賣場商品圖修改
RISE = 1.0  # 升高幾度就亮燈

led = Pin(LED_PIN, Pin.OUT)
sensor = ADC(4)  # RP2040 的內建溫度感測器固定在 ADC 4


def read_celsius():
    total = 0
    for _ in range(200):
        total += sensor.read_u16()
        time.sleep_ms(1)
    voltage = total / 200 * 3.3 / 65535
    return 27 - (voltage - 0.706) / 0.001721


base = read_celsius()
print("起始溫度：{:.1f} °C".format(base))

while True:
    now = read_celsius()
    led.value(now - base >= RISE)
    print("{:.1f} °C".format(now))
    time.sleep(0.5)
