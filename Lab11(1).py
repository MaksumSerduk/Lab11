import pandas as pd

# Словник з практичної роботи №5
people = {
    "Афанасенко": {"ім'я": "Віктор", "зріст": 180, "стать": "чоловік"},
    "Бардакова": {"ім'я": "Надія", "зріст": 165, "стать": "жінка"},
    "Білошапка": {"ім'я": "Максим", "зріст": 175, "стать": "чоловік"},
    "Бобро": {"ім'я": "Мар'яна", "зріст": 170, "стать": "жінка"},
    "Бруяка": {"ім'я": "Віталій", "зріст": 185, "стать": "чоловік"},
    "Помощнікова": {"ім'я": "Наталія", "зріст": 160, "стать": "жінка"},
    "Сердюк": {"ім'я": "Максим", "зріст": 186, "стать": "чоловік"},
    "Таратун": {"ім'я": "Поліна", "зріст": 168, "стать": "жінка"},
    "Трапезніков": {"ім'я": "Максим", "зріст": 178, "стать": "чоловік"},
    "Токар": {"ім'я": "Діана", "зріст": 166, "стать": "жінка"}
}

# Створення DataFrame
df = pd.DataFrame.from_dict(people, orient='index')
df.index.name = "Прізвище"

print("DataFrame")
print(df)

# Перші 3 рядки
print("\nПерші 3 рядки")
print(df.head(3))

# Типи даних
print("\nТипи даних")
for col in df.columns:
    print(f"{col}: {df[col].dtype}")

print("\nКількість рядків і стовпців")
print(df.shape)

# Статистика
stats = df.describe()
print("\nОписова статистика")
print(f"count {stats.loc['count','зріст']}")
print(f"mean  {stats.loc['mean','зріст']}")
print(f"std   {stats.loc['std','зріст']:.2f}")
print(f"min   {stats.loc['min','зріст']}")
print(f"25%   {stats.loc['25%','зріст']}")
print(f"50%   {stats.loc['50%','зріст']}")
print(f"75%   {stats.loc['75%','зріст']}")
print(f"max   {stats.loc['max','зріст']}")

# Новий стовпець: зріст у футах
df["зріст у футах"] = df["зріст"] / 30.48

print("\nDataFrame з новим стовпцем: зріст у футах")
print(df)

# Фільтрація
print("\nЛюди зі зростом > 175")
print(df[df["зріст"] > 175])

# Сортування
print("\nСортування за зростом (спадання)")
print(df.sort_values(by="зріст", ascending=False))

# Групування
print("\nСередній зріст за статтю")
gender_mean = df.groupby("стать")["зріст"].mean()
for gender, value in gender_mean.items():
    print(f"{gender}: {value:.1f}")

# Max зріст
print("\nМаксимальний зріст у кожній статі")
gender_max = df.groupby("стать")["зріст"].max()
for gender, value in gender_max.items():
    print(f"{gender}: {value}")

# Імена які не повторюються
unique_names = df["ім'я"].nunique()
print("\nКількість унікальних імен")
print(f"{unique_names}  (кількість унікальних імен, тобто імена не повторюються)")