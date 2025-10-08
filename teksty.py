def policz_słowa(tekst: str) -> int:
    """Zwraca liczbę słów w tekście."""
    return len(tekst.split())

def unikalne_słowa(tekst: str) -> set[str]:
    tekst = tekst.lower()
    words = tekst.split()
    return set(words)

def czy_zawiera(tekst: str, słowo: str) -> bool:
    return słowo.lower() in unikalne_słowa(tekst)