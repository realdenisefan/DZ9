import json
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Проверка наличия файла
events_file = Path("events (1).json")
if not events_file.exists():
    raise SystemExit("Файл events.json не найден")

# Загрузка данных
with events_file.open(encoding="utf-8") as f:
    data = json.load(f)

df = pd.DataFrame(data["events"])

# Преобразование времени
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Выделение типа атаки (первое слово сигнатуры)
df["sig_type"] = df["signature"].str.split().str[0]

# Анализ
counts_type = df["sig_type"].value_counts()
counts_full = df["signature"].value_counts()

print("Всего событий:", len(df))
print("\nРаспределение по типам атак:")
print(counts_type)

# Визуализация по типам атак
plt.figure(figsize=(10, 6))
counts_type.plot(kind="bar")
plt.title("Распределение типов событий ИБ")
plt.xlabel("Тип атаки")
plt.ylabel("Количество")
plt.tight_layout()
plt.savefig("signature_type_distribution.png")
plt.close()

# Визуализация по полным сигнатурам
plt.figure(figsize=(12, 6))
counts_full.plot(kind="bar")
plt.title("Распределение сигнатур атак")
plt.xlabel("Сигнатура")
plt.ylabel("Количество")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("signature_full_distribution.png")
plt.close()

# Сохранение данных
df.to_csv("events_df.csv", index=False)
counts_type.to_csv("signature_type_counts.csv")
counts_full.to_csv("signature_full_counts.csv")

print("Анализ завершён. Файлы сохранены.")

