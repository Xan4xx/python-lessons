file = open('travels.txt', 'r', encoding='utf-8-sig')
lines = file.readlines()
file.close()

travels = []

for line in lines:
    line = line.strip()
    if line:
        parts = line.split()
        date = parts[0] + ' ' + parts[1]
        departure = parts[2]
        destination = parts[3]
        distance = int(parts[4])
        fuel = int(parts[5])
        weight = int(parts[6])
        travels.append([date, departure, destination, distance, fuel, weight])

gruz_po_dnyam = {}
for trip in travels:
    day = trip[0]
    cargo = trip[5]
    if day in gruz_po_dnyam:
        gruz_po_dnyam[day] += cargo
    else:
        gruz_po_dnyam[day] = cargo

luchshiy_den = ''
max_gruz = 0
for day, cargo in gruz_po_dnyam.items():
    if cargo > max_gruz:
        max_gruz = cargo
        luchshiy_den = day

print("1. Больше всего грузов перевезено", luchshiy_den, "-", max_gruz, "кг")

gruz_iz_lipki = 0
for trip in travels:
    if trip[1] == 'Липки':
        gruz_iz_lipki += trip[5]

print("2. Из Липки отправлено", gruz_iz_lipki, "кг грузов")


rashod_po_punktam = {}
kolvo_po_punktam = {}

for trip in travels:
    punkt = trip[2]
    rashod = trip[4]
    if punkt not in rashod_po_punktam:
        rashod_po_punktam[punkt] = 0
        kolvo_po_punktam[punkt] = 0
    rashod_po_punktam[punkt] += rashod
    kolvo_po_punktam[punkt] += 1

hudshiy_punkt = ''
max_sred_rashod = 0

for punkt in rashod_po_punktam:
    sred_rashod = rashod_po_punktam[punkt] / kolvo_po_punktam[punkt]
    if sred_rashod > max_sred_rashod:
        max_sred_rashod = sred_rashod
        hudshiy_punkt = punkt

print("3. Наибольший средний расход бензина в пункте:", hudshiy_punkt)
print("   Средний расход:", round(max_sred_rashod, 2), "л")
