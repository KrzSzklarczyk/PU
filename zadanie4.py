import teksty as t

def analizuj(slowo, tekst):
    print(f'dlugosc: {t.policz_słowa(tekst)}')
    print(f'unikalne: {t.unikalne_słowa(tekst)}')
    print(f'czy zawiera "{slowo}" : {t.czy_zawiera(slowo, tekst)}')

def main():
    text = input('podaj tekst: ')
    slowo = input('podaj slowo: ')

    analizuj(slowo, text)

if __name__ == "__main__":
    main()