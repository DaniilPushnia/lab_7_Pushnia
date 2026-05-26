import csv
import random
from datetime import date
from faker import Faker

def generate_data():
    fake = Faker(locale='uk_UA')
    
    male_patronymics = [
        "Олександрович", "Іванович", "Васильович", "Петрович", "Миколайович",
        "Володимирович", "Михайлович", "Сергійович", "Андрійович", "Дмитрович",
        "Юрійович", "Вікторович", "Анатолійович", "Богданович", "Тарасович",
        "Григорович", "Романович", "Віталійович", "Степанович", "Павлович"
    ]
    
    female_patronymics = [
        "Олександрівна", "Іванівна", "Василівна", "Петрівна", "Миколаївна",
        "Володимирівна", "Михайлівна", "Сергіївна", "Андріївна", "Дмитрівна",
        "Юріївна", "Вікторівна", "Анатоліївна", "Богданівна", "Тарасівна",
        "Григорівна", "Романівна", "Віталіївна", "Степанівна", "Павлівна"
    ]

    employees = []
    
    start_date = date(1946, 1, 1)
    end_date = date(2011, 12, 31)

    for _ in range(300):
        emp = {
            "Прізвище": fake.last_name_male(),
            "Ім’я": fake.first_name_male(),
            "По батькові": random.choice(male_patronymics),
            "Стать": "Чоловіча",
            "Дата народження": fake.date_between(start_date=start_date, end_date=end_date).strftime("%Y-%m-%d"),
            "Посада": fake.job(),
            "Місто проживання": fake.city(),
            "Адреса проживання": fake.address().replace('\n', ', '), # Убираем переносы строк в адресе
            "Телефон": fake.phone_number(),
            "Email": fake.email()
        }
        employees.append(emp)

    for _ in range(200):
        emp = {
            "Прізвище": fake.last_name_female(),
            "Ім’я": fake.first_name_female(),
            "По батькові": random.choice(female_patronymics),
            "Стать": "Жіноча",
            "Дата народження": fake.date_between(start_date=start_date, end_date=end_date).strftime("%Y-%m-%d"),
            "Посада": fake.job(),
            "Місто проживання": fake.city(),
            "Адреса проживання": fake.address().replace('\n', ', '),
            "Телефон": fake.phone_number(),
            "Email": fake.email()
        }
        employees.append(emp)

    random.shuffle(employees)
    return employees

def save_to_csv(data, filename="employees.csv"):
    fieldnames = ["Прізвище", "Ім’я", "По батькові", "Стать", "Дата народження", 
                  "Посада", "Місто проживання", "Адреса проживання", "Телефон", "Email"]
    
    with open(filename, mode='w', encoding='utf-8', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)

if __name__ == "__main__":
    print("Генерація даних...")
    employees_data = generate_data()
    save_to_csv(employees_data)
    print("Файл 'employees.csv' успішно створено! Згенеровано 500 записів.")