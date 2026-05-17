import sys
import pandas as pd
import matplotlib.pyplot as plt

# Укажите путь к файлу (по умолчанию results.csv)
file_path = sys.argv[1] if len(sys.argv) > 1 else "results.csv"

# Читаем без заголовка, с разделителем ';'
df = pd.read_csv(file_path, sep=';', header=None,
                 names=['Преподаватель', 'Группа', 'Оценка'])

# Приводим все значения к строкам и удаляем лишние пробелы
df = df.astype(str).apply(lambda col: col.str.strip())

# --- 1. Распределение по преподавателям ---
prep_counts = pd.crosstab(df['Преподаватель'], df['Оценка'])
prep_props = prep_counts.div(prep_counts.sum(axis=1), axis=0) * 100

ax = prep_props.plot(kind='bar', stacked=True, figsize=(10, 6),
                     colormap='Set2', edgecolor='black')
ax.set_title('Распределение оценок по преподавателям', fontsize=14)
ax.set_xlabel('Преподаватель')
ax.set_ylabel('Доля студентов, %')
ax.legend(title='Оценка', bbox_to_anchor=(1.02, 1), loc='upper left')
ax.set_ylim(0, 105)

# Подписи абсолютных значений внутри столбцов
for container in ax.containers:
    ax.bar_label(container, label_type='center', fontsize=9, color='white', fontweight='bold')

plt.tight_layout()
plt.show()

# --- 2. Распределение по группам ---
group_counts = pd.crosstab(df['Группа'], df['Оценка'])
group_props = group_counts.div(group_counts.sum(axis=1), axis=0) * 100

ax2 = group_props.plot(kind='bar', stacked=True, figsize=(10, 6),
                       colormap='Set2', edgecolor='black')
ax2.set_title('Распределение оценок по группам', fontsize=14)
ax2.set_xlabel('Группа')
ax2.set_ylabel('Доля студентов, %')
ax2.legend(title='Оценка', bbox_to_anchor=(1.02, 1), loc='upper left')
ax2.set_ylim(0, 105)

for container in ax2.containers:
    ax2.bar_label(container, label_type='center', fontsize=9, color='white', fontweight='bold')

plt.tight_layout()
plt.show()