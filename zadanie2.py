def analyse(dane: list[float]):
    if not dane:
        raise ValueError("Pusta lista danych – brak liczb do analizy.")
    suma = float(sum(dane))
    średnia = suma / len(dane)

    is_positive = lambda x: x > 0
    liczba_dodatnich = sum(1 for x in dane if is_positive(x))

    return {
        "suma": suma,
        "średnia": średnia,
        "liczba_dodatnich": liczba_dodatnich,
    }

def insert_data() -> list[float]:
    inp = input("Podaj liczby oddzielone spacja")
    inp = inp.split()
    result = [float(x) for x in inp]
    return result
        
def main():
    try:
        liczby = insert_data()
        wyniki = analyse(liczby)
    except Exception as e:
        print(f"Błąd: {e}")
        return
    
    print(f" Liczby: {liczby}")
    print(f" Suma: {wyniki['suma']}")
    print(f" Średnia: {wyniki['średnia']}")
    print(f" Liczba dodatnich: {wyniki['liczba_dodatnich']}")

if __name__ == "__main__":
    main()