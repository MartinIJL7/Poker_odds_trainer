from flask import Flask, render_template, request, session, redirect, url_for
import random

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # для сессий

# --- Данные (те же, что в исходнике) ---
pot_odds_map = {
    25: 17, 33: 20, 50: 25, 75: 30, 100: 33, 125: 36
}

draw_outs_map = {
    "ГатШот": (4, 9),
    "ФлешДро": (9, 19),
    "Двусторонний СтритДро": (8, 17),
    "Стрит ФлешДро двусторонний": (15, 31),
    "Стрит ФлешДро с дыркой": (12, 25)
}

# --- Вспомогательные функции для статистики ---
def init_stats():
    if 'stats' not in session:
        session['stats'] = {
            'pot_odds': {'total': 0, 'correct': 0},
            'draws': {'total': 0, 'correct': 0},
            'decision': {'total': 0, 'correct': 0}
        }

def update_stats(mode, is_correct):
    init_stats()
    session['stats'][mode]['total'] += 1
    if is_correct:
        session['stats'][mode]['correct'] += 1
    session.modified = True

def get_stats(mode):
    init_stats()
    return session['stats'][mode]

# --- Главная страница ---
@app.route('/')
def index():
    init_stats()
    return render_template('index.html')

# --- Режим 1: Ставка → Шансы банка ---
@app.route('/pot_odds', methods=['GET', 'POST'])
def pot_odds():
    init_stats()
    stats = get_stats('pot_odds')
    message = None
    question = None

    if request.method == 'POST':
        # обрабатываем ответ
        user_answer = request.form.get('answer')
        correct = request.form.get('correct')
        if user_answer and correct:
            try:
                user_val = int(user_answer)
                correct_val = int(correct)
                is_correct = (user_val == correct_val)
                update_stats('pot_odds', is_correct)
                if is_correct:
                    message = "✅ Верно!"
                else:
                    message = f"❌ Неверно. Правильно: {correct_val}%"
            except ValueError:
                message = "⚠️ Введите целое число."

    # генерируем новый вопрос
    bet = random.choice(list(pot_odds_map.keys()))
    correct_odds = pot_odds_map[bet]
    question = {'bet': bet, 'correct': correct_odds}

    # пересчитываем проценты
    total = stats['total']
    correct = stats['correct']
    wrong = total - correct
    cp = (correct / total * 100) if total else 0
    wp = (wrong / total * 100) if total else 0

    return render_template('pot_odds.html',
                           question=question,
                           stats={'total': total, 'correct': correct, 'wrong': wrong,
                                  'correct_pct': cp, 'wrong_pct': wp},
                           message=message)

# --- Режим 2: Комбинация → Ауты и % ---
@app.route('/draws', methods=['GET', 'POST'])
def draws():
    init_stats()
    stats = get_stats('draws')
    message = None
    question = None

    if request.method == 'POST':
        user_outs = request.form.get('outs')
        user_pct = request.form.get('pct')
        correct_outs = request.form.get('correct_outs')
        correct_pct = request.form.get('correct_pct')
        if user_outs and user_pct and correct_outs and correct_pct:
            try:
                uo = int(user_outs)
                up = int(user_pct)
                co = int(correct_outs)
                cp_val = int(correct_pct)
                is_correct = (uo == co and up == cp_val)
                update_stats('draws', is_correct)
                if is_correct:
                    message = "✅ Верно!"
                else:
                    message = f"❌ Неверно. Правильно: {co} аутов, {cp_val}%"
            except ValueError:
                message = "⚠️ Введите целые числа."

    # генерируем новый вопрос
    name = random.choice(list(draw_outs_map.keys()))
    correct_outs, correct_pct = draw_outs_map[name]
    question = {'name': name, 'correct_outs': correct_outs, 'correct_pct': correct_pct}

    total = stats['total']
    correct = stats['correct']
    wrong = total - correct
    cp = (correct / total * 100) if total else 0
    wp = (wrong / total * 100) if total else 0

    return render_template('draws.html',
                           question=question,
                           stats={'total': total, 'correct': correct, 'wrong': wrong,
                                  'correct_pct': cp, 'wrong_pct': wp},
                           message=message)

# --- Режим 3: Решение о колле ---
@app.route('/decision', methods=['GET', 'POST'])
def decision():
    init_stats()
    stats = get_stats('decision')
    message = None
    question = None

    if request.method == 'POST':
        user_choice = request.form.get('call')  # 'yes' или 'no'
        correct_call = request.form.get('correct_call')
        if user_choice and correct_call:
            user_bool = (user_choice == 'yes')
            correct_bool = (correct_call == 'True')
            is_correct = (user_bool == correct_bool)
            update_stats('decision', is_correct)
            if is_correct:
                message = "✅ Верно!"
            else:
                correct_word = "да" if correct_bool else "нет"
                message = f"❌ Неверно. Правильный ответ: {correct_word}."
            # добавим пояснение
            pot_odds = int(request.form.get('pot_odds'))
            draw_pct = int(request.form.get('draw_pct'))
            message += f" (шансы банка = {pot_odds}%, шанс доехать = {draw_pct}%)"

    # генерируем новый вопрос
    bet = random.choice(list(pot_odds_map.keys()))
    draw_name = random.choice(list(draw_outs_map.keys()))
    pot_odds = pot_odds_map[bet]
    draw_pct = draw_outs_map[draw_name][1]
    correct_call = (draw_pct > pot_odds)  # True - выгодно

    question = {
        'bet': bet,
        'draw_name': draw_name,
        'pot_odds': pot_odds,
        'draw_pct': draw_pct,
        'correct_call': correct_call
    }

    total = stats['total']
    correct = stats['correct']
    wrong = total - correct
    cp = (correct / total * 100) if total else 0
    wp = (wrong / total * 100) if total else 0

    return render_template('decision.html',
                           question=question,
                           stats={'total': total, 'correct': correct, 'wrong': wrong,
                                  'correct_pct': cp, 'wrong_pct': wp},
                           message=message)

@app.route('/reset_stats', methods=['POST'])
def reset_stats():
    # Очищаем всю статистику в сессии
    if 'stats' in session:
        session['stats'] = {
            'pot_odds': {'total': 0, 'correct': 0},
            'draws': {'total': 0, 'correct': 0},
            'decision': {'total': 0, 'correct': 0}
        }
        session.modified = True
    return redirect(url_for('index'))

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)