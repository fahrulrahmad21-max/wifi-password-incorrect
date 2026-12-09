LINE = "Our Wi-Fi password is 'incorrect', so when guests get it wrong the router just says 'your password is incorrect' — and they're right."

import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
