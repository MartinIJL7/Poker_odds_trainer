import random

# --- Данные ---
pot_odds_map = {
    25: 17,
    33: 20,
    50: 25,
    75: 30,
    100: 33,
    125: 36
}

draw_outs_map = {
    "ГатШот": (4, 9),
    "ФлешДро": (9, 19),
    "Двосторонний СтритДро": (8, 17),
    "Стрит ФлешДро двусторонний": (15, 31),
    "Стрит ФлешДро с дыркой": (12, 25)
}

# --- Режим 1: Ставка → Шансы банка ---
def mode_pot_odds():
    total = correct = 0
    print("\n🎲 Режим: СТАВКА ОППОНЕНТА → ШАНСЫ БАНКА")
    print("   Введите число (процент) или 'q' для выхода в меню.\n")

    while True:
        bet = random.choice(list(pot_odds_map.keys()))
        correct_odds = pot_odds_map[bet]

        answer = input(f"Ставка {bet}% ➜ шансы банка (%): ")
        if answer.lower() == 'q':
            break
        try:
            user_odds = int(answer)
        except ValueError:
            print("⚠️ Введите целое число или 'q'.\n")
            continue

        total += 1
        if user_odds == correct_odds:
            print("✅ Верно!")
            correct += 1
        else:
            print(f"❌ Неверно. Правильно: {correct_odds}%")

        wrong = total - correct
        cp = (correct / total) * 100 if total else 0
        wp = (wrong / total) * 100 if total else 0
        print(f"📊 Всего: {total} | Верно: {correct} ({cp:.1f}%) | Ошибок: {wrong} ({wp:.1f}%)\n")

    print("Возврат в главное меню.\n")


# --- Режим 2: Комбинация → Ауты и % ---
def mode_draws():
    total = correct = 0
    print("\n🃏 Режим: КОМБИНАЦИЯ → АУТЫ и ШАНС НА СЛЕДУЮЩЕЙ УЛИЦЕ")
    print("   Введите два числа через пробел: <ауты> <процент>  (или 'q' для выхода).\n")

    while True:
        name = random.choice(list(draw_outs_map.keys()))
        correct_outs, correct_pct = draw_outs_map[name]

        answer = input(f"{name} ➜ ауты и %: ")
        if answer.lower() == 'q':
            break

        parts = answer.split()
        if len(parts) != 2:
            print("⚠️ Нужно ввести два числа через пробел.\n")
            continue

        try:
            user_outs = int(parts[0])
            user_pct = int(parts[1])
        except ValueError:
            print("⚠️ Оба значения должны быть целыми числами.\n")
            continue

        total += 1
        if user_outs == correct_outs and user_pct == correct_pct:
            print("✅ Верно!")
            correct += 1
        else:
            print(f"❌ Неверно. Правильно: {correct_outs} аутов, {correct_pct}%")

        wrong = total - correct
        cp = (correct / total) * 100 if total else 0
        wp = (wrong / total) * 100 if total else 0
        print(f"📊 Всего: {total} | Верно: {correct} ({cp:.1f}%) | Ошибок: {wrong} ({wp:.1f}%)\n")

    print("Возврат в главное меню.\n")


# --- Режим 3: Решение о колле (без подсказок) ---
def mode_decision():
    total = correct = 0
    print("\n🧠 Режим: ВЫГОДНО ЛИ КОЛЛИРОВАТЬ?")
    print("   Даны ставка оппонента и ваше дро. Ответьте 'да' или 'нет' (или 'q' для выхода).")
    print("   Проценты не показываются — считайте в уме!\n")

    while True:
        bet = random.choice(list(pot_odds_map.keys()))
        draw_name = random.choice(list(draw_outs_map.keys()))
        pot_odds = pot_odds_map[bet]
        draw_pct = draw_outs_map[draw_name][1]

        # Колл выгоден, если шанс доехать больше шансов банка
        correct_call = (draw_pct > pot_odds)

        answer = input(f"Ставка оппонента {bet}%, у вас {draw_name}. Коллировать? ").strip().lower()
        if answer == 'q':
            break

        if answer in ['да', 'yes', 'y', 'д', 'lf', 'ага', 'конечно']:
            user_call = True
        elif answer in ['нет', 'no', 'n', 'н', 'ytn', 'неа', 'не']:
            user_call = False
        else:
            print("⚠️ Пожалуйста, ответьте 'да' или 'нет'.\n")
            continue

        total += 1
        if user_call == correct_call:
            print("✅ Верно!")
            correct += 1
        else:
            correct_word = "да" if correct_call else "нет"
            print(f"❌ Неверно. Правильный ответ: {correct_word}.")
            print(f"   Пояснение: шансы банка = {pot_odds}%, шанс доехать = {draw_pct}%.")

        wrong = total - correct
        cp = (correct / total) * 100 if total else 0
        wp = (wrong / total) * 100 if total else 0
        print(f"📊 Всего: {total} | Верно: {correct} ({cp:.1f}%) | Ошибок: {wrong} ({wp:.1f}%)\n")

    print("Возврат в главное меню.\n")


# --- Главное меню ---
def main():
    while True:
        print("=" * 50)
        print("🎯 ПОКЕРНЫЙ ТРЕНАЖЁР")
        print("1. Ставка оппонента → Шансы банка")
        print("2. Комбинация → Ауты и шанс на следующей улице")
        print("3. Решение о колле (без подсказок)")
        print("0. Выход")
        choice = input("Выберите режим (0-3): ").strip()

        if choice == '1':
            mode_pot_odds()
        elif choice == '2':
            mode_draws()
        elif choice == '3':
            mode_decision()
        elif choice == '0':
            print("👋 До свидания!")
            break
        else:
            print("⚠️ Пожалуйста, введите число от 0 до 3.\n")

if __name__ == "__main__":
    main()
