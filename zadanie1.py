print("Zadanie 1 Kalkulator logiczno-matematyczny ")
while True:
    try:
        a = int(input("Podaj liczbę całkowitą A: "))
        b = int(input("Podaj liczbę całkowitą B: "))
        break
    except ValueError:
        print("Błąd: podaj poprawne liczby całkowite.\n")

dodawanie = a + b
odejmowanie = a - b
mnozenie = a * b

dzielenie = a / b
dzielenie_txt = f"{a} / {b} = {dzielenie}"

print("\nWyniki:")
print(f"{a} + {b} = {dodawanie}")
print(f"{a} - {b} = {odejmowanie}")
print(f"{a} * {b} = {mnozenie}")
print(dzielenie_txt)

if a > b:
    con = "większa"
elif a < b:
    con = "mniejsza"
else:
    con = "równa"

print(f"\nLiczba A ({a}) jest {con} liczbie B ({b}).")

