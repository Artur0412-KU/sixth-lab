import csv
from datetime import datetime
from openpyxl import Workbook

try:
    data = list(csv.DictReader(open('people_data.csv', encoding='utf-8-sig')))
except:
    print("Повідомлення про відсутність, або проблеми при відкритті файлу CSV")
    exit()

try:
    wb = Workbook()
    wb.remove(wb.active)
    sheets = {k: wb.create_sheet(k) for k in ['all', 'younger_18', '18-45', '45-70', 'older_70']}
    counters = {k: 1 for k in sheets}
    
    for s in sheets.values():
        s.append(['№', 'Прізвище', "Ім'я", 'По батькові', 'Дата народження', 'Вік'])
    
    for p in data:
        bd = datetime.strptime(p['Дата народження'], '%d.%m.%Y')
        today = datetime.now()
        age = today.year - bd.year - ((today.month, today.day) < (bd.month, bd.day))
        
        row = [counters['all'], p['Прізвище'], p["Ім'я"], p['По батькові'], p['Дата народження'], age]
        sheets['all'].append(row)
        counters['all'] += 1
        
        sheet_key = 'younger_18' if age < 18 else '18-45' if age <= 45 else '45-70' if age <= 70 else 'older_70'
        row[0] = counters[sheet_key]
        sheets[sheet_key].append(row[:])
        counters[sheet_key] += 1
    
    wb.save('people_data.xlsx')
    print("Ok")
except:
    print("Повідомлення про неможливість створення XLSX файлу")