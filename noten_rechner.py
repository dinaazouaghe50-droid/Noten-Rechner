print("=== Noten-Rechner ===")

# 1. الاسم وعدد المواد
name = input("Wie heißt du? ")
anzahl = int(input("Wie viele Fächer hast du? "))

# 2. صندوق النقط
noten = []

# 3. كنسولو على كل نقطة
for i in range(anzahl):
    note = float(input(f"Note für Fach {i+1}: "))
    noten.append(note)

# 4. كنحسبو المجموع
gesamt = 0
for n in noten:
    gesamt = gesamt + n

# 5. كنحسبو المعدل
durchschnitt = gesamt / anzahl

# 6. كنوريو النتيجة
print(f"\n{name}, dein Durchschnitt ist: {durchschnitt}")

if durchschnitt >= 10:
    print("Herzlichen Glückwunsch! Bestanden!")
elif durchschnitt >= 8:
    print("Fast geschafft! Noch ein bisschen lernen.")
else:
    print("Nicht bestanden. Nicht aufgeben!")