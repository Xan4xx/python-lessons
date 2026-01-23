from datetime import datetime

with open('Perepis.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

people = []
for line in lines:
    line = line.strip()
    if line:
        parts = line.split()
        surname, name, patronymic, date_str = parts[0], parts[1], parts[2], parts[3]
        birth_year = datetime.strptime(date_str, "%d.%m.%Y").year
        people.append((surname, name, patronymic, birth_year))

#Фамилии и счёт жителей до 1978
print("а) Фамилии жителей, родившихся до 1978 года:")
count = 0
for p in people:
    if p[3] < 1978:
        print(p[0])
        count += 1
print("Общее число жителей, родившихся до 1978 года: " + str(count))

#Поиск по диапазону
start = int(input("Год начала диапазона: "))
end = int(input("Год конца диапазона: "))

print("Люди, родившиеся в диапазоне " + str(start) + "–" + str(end) + ":")
found = False
for p in people:
    if start <= p[3] <= end:
        full_name = p[0] + " " + p[1] + " " + p[2]
        print(full_name + ", " + str(p[3]) + " г.р.")
        found = True

if not found:
    print("Людей нет")