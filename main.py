# Gambling Game

# Importowanie modułów
import random

# Zmienne globalne
MAX_LINES = 3
MAX_BET = 100
MIN_BET = 1

ROWS = 3
COLS = 3

symbol_count = {
    "A": 2,
    "B": 4,
    "C": 6,
    "D": 8
}

symbol_value = {
    "A": 5,
    "B": 4,
    "C": 3,
    "D": 2
}

# Ile chcesz wpłacić pieniędzy?


def deposit():
    while True:
        amount = input("Ile chcesz wpłacić pieniędzy? $")
        if amount.isdigit():  # Ta metoda sprawdza czy użytkownik wpisał liczbę naturalną
            amount = int(amount)  # Zamiana string na integer
            if amount > 0:  # Sprawdzenie czy użytkownik wpłacił przynajmniej 1$
                break
            else:
                print("Musisz wpłacić min 1$.")
        else:
            print("Proszę wpisać liczbę.")
    return amount


# Na ile linii chcesz grać?
def get_number_of_lines():  # Identyczna funkcja jak w deposit() ale pytająca o linie
    while True:
        lines = input(f"Na ile linii chcesz postawić zakład (1-{MAX_LINES})? ")
        if lines.isdigit():
            lines = int(lines)
            if 0 < lines <= MAX_LINES:
                break
            else:
                print("Wprowadź prawidłową liczbę linii.")
        else:
            print("Proszę wpisać liczbę.")
    return lines


# Ile chcesz postawić na każdą linie
def get_bet():
    while True:
        bet = input("Ile chcesz postawić na każdą linię? $")
        if bet.isdigit():
            bet = int(bet)
            if MIN_BET <= bet <= MAX_BET:
                break
            else:
                print(f"Stawka musi być pomiędzy ${MIN_BET} - ${MAX_BET}.")
        else:
            print("Proszę wpisać liczbę.")
    return bet


# Algoryt losowania symboli do maszyny
def get_slot_machine_spin(rows, cols, symbols):
    all_symbols = []
    for symbol, symbol_count in symbols.items():  # Dodanie wszystkich symboli do listy
        for _ in range(symbol_count):
            all_symbols.append(symbol)

    columns = []
    for _ in range(cols):
        column = []
        current_symbols = all_symbols[:]
        for _ in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)
        columns.append(column)

    return columns


def print_slot_machine(columns):
    for row in range(len(columns[0])):
        for i, column in enumerate(columns):
            if i != len(columns) - 1:
                print(column[row], end=" | ")
            else:
                print(column[row], end="")

        print()


def check_winnings(columns, lines, bet, values):
    winnings = 0
    winning_lines = []
    for line in range(lines):
        symbol = columns[0][line]
        for column in columns:
            symbol_to_check = column[line]
            if symbol != symbol_to_check:
                break
        else:
            winnings += values[symbol] * bet
            winning_lines.append(line + 1)

    return winnings, winning_lines


def spin(balance):
    lines = get_number_of_lines()

    while True:
        bet = get_bet()
        total_bet = bet * lines

        if total_bet > balance:
            print("Masz niewystarczająco środków na koncie, aby postawić taką kwote.")
            print(f"Twoje aktualne saldo wynosi ${balance}.")
        else:
            break

    print(
        f"Postawiłeś ${bet} na {lines} linie. Całkowity zakład wynosi ${total_bet}.")

    slots = get_slot_machine_spin(ROWS, COLS, symbol_count)
    print_slot_machine(slots)

    winnings, winning_lines = check_winnings(slots, lines, bet, symbol_value)
    print(f"Wygrałeś ${winnings}.")
    print(f"Wygrałeś na liniach:", *winning_lines)
    return winnings - total_bet


# Funkcja uruchomienia programu
def main():
    balance = deposit()
    while True:
        print(f"Aktualne saldo wynosi ${balance}.")
        answer = input(
            "Naciśnij enter aby zagrać, lub \"q\" aby wyjść.")
        if answer == "q":
            break
        balance += spin(balance)

    print(f"Wyszedłeś z ${balance}")


# Uruchomienie programu
main()
