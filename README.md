# Pico 相容開發板（RP2040）

用 Python 寫幾行程式，讓板上的燈閃起來，再用手指觸發晶片內建的溫度感測器。不用焊接、不用接線。

本商品是相容板，不是 Raspberry Pi 官方產品。

## 內容物

- RP2040 開發板 ×1（Type-C 或 Micro USB，依下單規格；不含排針）

## 需要自備

- 可傳輸資料的 USB 線（只能充電的線不行），接頭依你買的規格：Type-C 或 Micro USB
- 電腦：macOS、Windows 或 Linux

## 第一次上手

### 步驟 1：裝 MicroPython

1. 到 <https://micropython.org/download/RPI_PICO/> 下載最新穩定版的 `.uf2` 檔。
2. 按住板子上的 **BOOTSEL**（有些板子標示 **BOOT**）鍵，插上電腦後放開，會出現名為 `RPI-RP2` 的磁碟。
3. 把 `.uf2` 拖進去。磁碟會自動消失，這是正常的。

### 步驟 2：裝 Thonny

到 <https://thonny.org> 下載安裝並打開，點右下角，選 **MicroPython (Raspberry Pi Pico)**。下方視窗出現 `>>>` 就是連上了。

### 步驟 3：執行第一支程式

用 Thonny 打開 `examples/01_blink.py`，按上方綠色的執行鍵。

**板上的燈每半秒閃一次就完成了。**

### 步驟 4：讓它插電就自動執行

在 Thonny 選「檔案 → 另存新檔 → Raspberry Pi Pico」，檔名填 `main.py`。之後只要插電就會執行。

## 範例

| 檔案 | 效果 |
|---|---|
| `examples/01_blink.py` | 板上的燈閃爍 |
| `examples/02_temperature.py` | 用手指按住中間的主晶片，溫度升高就亮燈，畫面同時顯示溫度 |

## 常見問題

**燈不亮**

- 請對照板子背面絲印或賣場商品圖，確認板上 LED 的腳位，修改程式最上面的 `LED_PIN`。

**沒有出現 `RPI-RP2` 磁碟**

- 換一條可傳輸資料的 USB 線，並直接插電腦，不經過集線器。
- 要先按住按鍵再插線，插好才放開。

**Thonny 連不上**

- 按 Thonny 的紅色停止鍵，再重新插拔板子。
- 關掉其他正在使用這個序列埠的程式，例如 Arduino IDE。
- Linux 出現 Permission denied：多數發行版執行 `sudo usermod -aG dialout $USER`，登出再登入。

**溫度不準**

- 內建感測器量的是晶片溫度，通常比室溫高，適合看變化，不適合當溫度計。手指按住沒反應時，把 `RISE` 調小。
