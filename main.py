print("\nCześć jestem Health pomogę ci zadbać o twoje zdrowie proszę powiedz mi coś o sobie\n")
print("Odpowiedz na klika pytań i zaczynamy działać !\n")

plec = input("Jakiej jesteś płci? mężczyzna wpisz M lub kobieta wpisz K\n")
imie = input("Jak masz na imię?\n")
print(f"Cześć {imie} fajnie że chesz coś zmienić\n")

wiek = int(input("Ile masz lat?\n"))
waga = float(input("Jaką masz aktualnie wagę na czczo (kg)?\n"))
wzrost = int(input("Jaki masz wzrost (cm)?\n"))

aktywnosc = input("Twoja aktywność (niska, średnia, wysoka) lub 'pomoc': ").lower()

if aktywnosc == "pomoc":
    print("\n--- POMOC ---\nNiska: siedząca\nŚrednia: 2-3 treningi\nWysoka: praca fizyczna + treningi\n--------------\n")
    aktywnosc = input("Teraz wybierz: niska, średnia lub wysoka: ").lower()

# --- PODSTAWOWE OBLICZENIA ---
woda = waga * 0.035

if plec.upper() == "M":
    bmr = (10 * waga) + (6.25 * wzrost) - (5 * wiek) + 5
else:
    bmr = (10 * waga) + (6.25 * wzrost) - (5 * wiek) - 161

if aktywnosc == "niska":
    cpm = bmr * 1.2
elif aktywnosc == "średnia":
    cpm = bmr * 1.5
else:
    cpm = bmr * 1.8

BMI = round(waga / (wzrost / 100)**2, 2)
print(f"\nTwoje BMI: {BMI}")

# --- LOGIKA CELU ---
if BMI < 18.5:
    print(f"Masz niedowagę. {imie}, musisz jeść więcej!")
    cel = cpm + 300
    wiadomosc_cel = "żeby zdrowo przybrać na wadze"
elif 18.5 <= BMI < 25:
    print("Twoja waga jest idealna! Tak trzymaj.")
    wybor = input("Chcesz przytyć (+), schudnąć (-), czy utrzymać (0)? ")
    if wybor == "+":
        cel = cpm + 300
        wiadomosc_cel = "żeby zbudować masę mięśniową"
    elif wybor == "-":
        cel = cpm - 300
        wiadomosc_cel = "żeby się wyrzeźbić"
    else:
        cel = cpm
        wiadomosc_cel = "żeby utrzymać swoją idealną wagę"
elif 25 <= BMI < 30:
    print("Masz nadwagę. Zalecany lekki deficyt.")
    cel = cpm - 300
    wiadomosc_cel = "żeby zdrowo schudnąć"
else:
    print("BMI wskazuje na otyłość.")
    cel = cpm - 500
    wiadomosc_cel = "żeby zredukować wagę"

# --- OBLICZENIA MAKRO ---
czy_trenuje = input("\nCzy trenujesz? (trenuje / nie): ").lower()

if czy_trenuje == "trenuje":
    bialko_g = waga * 2
    tluszcz_g = (cel * 0.25) / 9
    wegle_g = (cel - (bialko_g * 4) - (tluszcz_g * 9)) / 4
    wiadomosc_makro = "Wyliczono pod trening (2g białka/kg)"
else:
    bialko_g = (cel * 0.20) / 4
    tluszcz_g = (cel * 0.25) / 9
    wegle_g = (cel * 0.55) / 4
    wiadomosc_makro = "Wyliczono standardowo"

blonnik = (cel / 1000) * 14

# --- WYŚWIETLANIE WYNIKÓW (TYLKO RAZ NA KOŃCU) ---
print("\n" + "="*30)
print(f"WYNIKI DLA: {imie.upper()}")
print(f"Woda: {woda:.2f} L dziennie.")
print(f"Kalorie: {int(cel)} kcal {wiadomosc_cel}.")
print("-" * 30)
print(f"Makroskładniki ({wiadomosc_makro}):")
print(f"- Białko: {int(bialko_g)} g")
print(f"- Tłuszcze: {int(tluszcz_g)} g")
print(f"- Węglowodany: {int(wegle_g)} g")
print(f"- Błonnik: {int(blonnik)} g (minimum)")
print("="*30)