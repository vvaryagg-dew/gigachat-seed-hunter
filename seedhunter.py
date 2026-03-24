import random
import string
from datetime import datetime, timedelta

target_passwords = [
    r"Kboc#M3}2Ni$",
    r"flQ[5_fo4UT@",
    r")B&wF7(\ZoEm",
    r"7M~j%Ax,p]0p",
    r":>&>LkwG~$Nx"
]

chars = string.ascii_letters + string.digits + string.punctuation

def generate(seed):
    random.seed(seed)
    return [
        ''.join(random.choices(chars, k=12))
        for _ in range(5)
    ]

base_time = datetime(2026, 3, 24, 11, 11, 0)

window_seconds = 3600

found = False

for offset in range(-window_seconds, window_seconds):
    t = base_time + timedelta(seconds=offset)
    seed = int(t.timestamp())
    
    generated = generate(seed)
    
    if generated == target_passwords:
        print("Найден SEED:", seed)
        print("Время:", t)
        found = True
        break

if not found:
    print("Не найдено")