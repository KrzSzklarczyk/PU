def convert_list_to_set() -> set[str]:
    dane = input()
    if not dane:
        raise ValueError("Pusta lista danych brak liczb do analizy.")
    input_data = dane.split(" ")
    return set(input_data)

def analyse(first, second):
    wspólne = first & second
    unikalne_A = first - second
    unikalne_B = second - first
    pełna = first | second

    print("\nWyniki:")
    print(f" • Wspólne produkty: { (wspólne) }")
    print(f" • Unikalne dla A:  { (unikalne_A) }")
    print(f" • Unikalne dla B:  { (unikalne_B) }")
    print(f" • Pełna lista:     { (pełna) }")

def main():
    try:
        first_set = convert_list_to_set()
        second_set = convert_list_to_set()
    except Exception as e:
        print(f"Błąd: {e}")
        return
    
    analyse(first_set, second_set)

if __name__ == "__main__":
    main()