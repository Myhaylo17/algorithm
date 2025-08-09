from collections import deque

# Функція для перевірки, чи знаходиться клітинка всередині дошки
def is_within_board(x, y, N):
    return 1 <= x <= N and 1 <= y <= N

# Функція для знаходження мінімальної кількості ходів коня та самих ходів
def min_knight_moves(N, knightPos, targetPos):
    # Всі можливі рухи коня (Г-подібні ходи)
    moves = [
        (2, 1), (2, -1), (-2, 1), (-2, -1),
        (1, 2), (1, -2), (-1, 2), (-1, -2)
    ]

    # Ініціалізація черги для BFS
    queue = deque([(knightPos[0], knightPos[1], 0, [(knightPos[0], knightPos[1])])])  # (x, y, к-ть ходів, шлях)
                                                   #список який зберігає, який зберігає шлях коня від початкової до поточної позиції.
    # Відвідані клітинки, уникання повторних ходів
    visited = set()
    visited.add((knightPos[0], knightPos[1]))

    # BFS  # поки черга не пуста ми перевіряємо
    while queue:
        x, y, dist, path = queue.popleft()    # перевіряємо кількість ходів, які зробив кінь до цієї клітинки
                                             # та  список клітинок, через які кінь дійшов до цієї точки.

        # Якщо досягли цільової позиції
        if (x, y) == (targetPos[0], targetPos[1]):
            return dist, path

        # Перебираємо всі можливі ходи коня
        for dx, dy in moves:
            new_x, new_y = x + dx, y + dy # поточна координата змінюється на dx and dy
            if is_within_board(new_x, new_y, N) and (new_x, new_y) not in visited: ## перевірка чи клітинка є на дошці і чи хід не повторюється
                visited.add((new_x, new_y))                                    ## якщо хід не вотрорюється записуємо у зміну visited
                queue.append((new_x, new_y, dist + 1, path + [(new_x, new_y)]))

    return -1, []  # Якщо ціль недосяжна

# Вхідні дані
N = 6
knightPos = (4, 5)
targetPos = (1, 1)

# Виклик функції
result, path = min_knight_moves(N, knightPos, targetPos)

# Вивід результату
if result != -1:           #якщо функція знайшла шлях до точки
    print(f"Мінімальна кількість ходів коня: {result}")
    print("Шлях коня:")
    for step in path:
        print(step)
else:
    print("Ціль недосяжна")
