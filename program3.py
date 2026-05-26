import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
import sys

def calculate_age(birthdate_str):
    """Обчислює кількість повних років на поточну дату."""
    birthdate = datetime.strptime(birthdate_str, "%Y-%m-%d")
    today = datetime.today()
    return today.year - birthdate.year - ((today.month, today.day) < (birthdate.month, birthdate.day))

def get_age_category(age):
    """Визначає вікову категорію співробітника."""
    if age < 18:
        return 'younger_18'
    elif 18 <= age <= 45:
        return '18-45'
    elif 45 < age <= 70:
        return '45-70'
    else:
        return 'older_70'

def main():
    csv_filename = "employees.csv"


    try:
        df = pd.read_csv(csv_filename, encoding='utf-8')
        print("Ok")
    except Exception:
        print("Повідомлення про відсутність, або проблеми при відкритті файлу CSV")
        sys.exit(1)


    df['Вік'] = df['Дата народження'].apply(calculate_age)
    df['Вікова категорія'] = df['Вік'].apply(get_age_category)

    gender_counts = df['Стать'].value_counts()
    print("\n--- Розподіл за статтю ---")
    print(gender_counts.to_string())

    plt.figure(figsize=(8, 6))
    gender_counts.plot(kind='pie', autopct='%1.1f%%', colors=['#ff9999', '#66b3ff'])
    plt.title('Розподіл співробітників за статтю')
    plt.ylabel('') 
    plt.show()


    age_order = ['younger_18', '18-45', '45-70', 'older_70']
    age_counts = df['Вікова категорія'].value_counts().reindex(age_order, fill_value=0)
    
    print("\n--- Розподіл за віковими категоріями ---")
    print(age_counts.to_string())

    plt.figure(figsize=(8, 6))
    age_counts.plot(kind='bar', color='lightgreen', edgecolor='black')
    plt.title('Розподіл співробітників за віковими категоріями')
    plt.xlabel('Вікова категорія')
    plt.ylabel('Кількість')
    plt.xticks(rotation=0)
    plt.show()

    gender_age_counts = df.groupby(['Вікова категорія', 'Стать']).size().unstack(fill_value=0)
    gender_age_counts = gender_age_counts.reindex(age_order, fill_value=0)

    print("\n--- Розподіл за статтю в кожній віковій категорії ---")
    print(gender_age_counts.to_string())

    gender_age_counts.plot(kind='bar', figsize=(10, 6), color=['#ff9999', '#66b3ff'], edgecolor='black')
    plt.title('Розподіл за статтю в кожній віковій категорії')
    plt.xlabel('Вікова категорія')
    plt.ylabel('Кількість')
    plt.xticks(rotation=0)
    plt.legend(title='Стать')
    plt.show()

if __name__ == "__main__":
    main()