import pandas as pd
from datetime import datetime
import sys

def calculate_age(birthdate_str):
    """Обчислює кількість повних років на поточну дату."""
    birthdate = datetime.strptime(birthdate_str, "%Y-%m-%d")
    today = datetime.today()

    age = today.year - birthdate.year - ((today.month, today.day) < (birthdate.month, birthdate.day))
    return age

def format_sheet(df):
    """Форматує датафрейм під вимоги вікових аркушів (№, ПІБ, Дата, Вік)."""
    columns_to_keep = ['Прізвище', 'Ім’я', 'По батькові', 'Дата народження', 'Вік']
    filtered_df = df[columns_to_keep].copy()
    
    filtered_df.insert(0, '№', range(1, len(filtered_df) + 1))
    return filtered_df

def main():
    csv_filename = "employees.csv"
    xlsx_filename = "employees.xlsx"


    try:
        df = pd.read_csv(csv_filename, encoding='utf-8')
    except Exception:
        print("Повідомлення про відсутність, або проблеми при відкритті файлу CSV")
        sys.exit(1)

    df['Вік'] = df['Дата народження'].apply(calculate_age)

    younger_18 = df[df['Вік'] < 18]
    age_18_45 = df[(df['Вік'] >= 18) & (df['Вік'] <= 45)]
    age_45_70 = df[(df['Вік'] > 45) & (df['Вік'] <= 70)]
    older_70 = df[df['Вік'] > 70]

    try:
        with pd.ExcelWriter(xlsx_filename, engine='openpyxl') as writer:
            df_all = df.drop(columns=['Вік'])
            df_all.to_excel(writer, sheet_name='all', index=False)
            
            format_sheet(younger_18).to_excel(writer, sheet_name='younger_18', index=False)
            format_sheet(age_18_45).to_excel(writer, sheet_name='18-45', index=False)
            format_sheet(age_45_70).to_excel(writer, sheet_name='45-70', index=False)
            format_sheet(older_70).to_excel(writer, sheet_name='older_70', index=False)
            
        print("Ok")
    except Exception:
        print("Повідомлення про неможливість створення XLSX файлу")

if __name__ == "__main__":
    main()