import csv
from datetime import datetime
import matplotlib.pyplot as plt

try:
    data = list(csv.DictReader(open('people_data.csv', encoding='utf-8-sig')))
    print("Ok")
except:
    print("Повідомлення про відсутність, або проблеми при відкритті файлу CSV")
    exit()

gc, ac, gac = {'Чоловіча': 0, 'Жіноча': 0}, {k: 0 for k in ['<18', '18-45', '45-70', '>70']}, \
              {'Чоловіча': {k: 0 for k in ['<18', '18-45', '45-70', '>70']}, 
               'Жіноча': {k: 0 for k in ['<18', '18-45', '45-70', '>70']}}

for p in data:
    bd = datetime.strptime(p['Дата народження'], '%d.%m.%Y')
    age = datetime.now().year - bd.year - ((datetime.now().month, datetime.now().day) < (bd.month, bd.day))
    cat = '<18' if age < 18 else '18-45' if age <= 45 else '45-70' if age <= 70 else '>70'
    gc[p['Стать']] += 1
    ac[cat] += 1
    gac[p['Стать']][cat] += 1

print("\n=== За статтю ===\n" + '\n'.join(f"{k}: {v}" for k, v in gc.items()))
print("\n=== За віком ===\n" + '\n'.join(f"{k}: {v}" for k, v in ac.items()))
print("\n=== За статтю та віком ===")
for g in gac:
    print(f"\n{g}:\n" + '\n'.join(f"  {k}: {v}" for k, v in gac[g].items()))

def plot(vals, title, file, colors, labels=None):
    plt.figure(figsize=(10, 6))
    if labels:
        x = range(len(labels))
        plt.bar([i-0.175 for i in x], vals[0], 0.35, label='Чоловіки', color='blue')
        plt.bar([i+0.175 for i in x], vals[1], 0.35, label='Жінки', color='pink')
        plt.xticks(x, labels)
        plt.legend()
    else:
        plt.bar(range(len(vals)), list(vals.values()), color=colors)
        plt.xticks(range(len(vals)), vals.keys())
    plt.title(title)
    plt.ylabel('Кількість')
    plt.tight_layout()
    plt.savefig(file)
    plt.show()

plot(gc, 'За статтю', 'gender.png', ['blue', 'pink'])
plot(ac, 'За віком', 'age.png', ['green', 'orange', 'red', 'purple'])
plot([list(gac['Чоловіча'].values()), list(gac['Жіноча'].values())], 'За статтю та віком', 'gender_age.png', None, list(ac.keys()))