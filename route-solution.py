from collections import deque

n, m = map(int, input("Введите количество городов и маршрутов через пробел: ").split())

# Списки для хранения маршрутов
g = [[] for _ in range(n + 1)]   # обычный граф
gr = [[] for _ in range(n + 1)]  # обратный граф для поиска связных групп

print("Введите маршруты (каждая пара a b с новой строки):")
for _ in range(m):
    a, b = map(int, input().split())
    g[a].append(b)   # маршрут из a в b
    gr[b].append(a)  # обратный маршрут для поиска групп

visited = [False] * (n + 1)
order = []

for i in range(1, n + 1):
    if not visited[i]:
        stack = [i]
        temp_stack = []
        while stack:
            v = stack.pop()
            if visited[v]:
                continue
            visited[v] = True
            temp_stack.append(v)
            for u in g[v]:
                if not visited[u]:
                    stack.append(u)
        order.extend(temp_stack[::-1])

# Находим группы городов, которые связаны между собой
comp = [-1] * (n + 1)  # номер группы для каждого города
current_comp = 0

for v in reversed(order):
    if comp[v] == -1:
        stack = [v]
        comp[v] = current_comp
        while stack:
            x = stack.pop()
            for u in gr[x]:
                if comp[u] == -1:
                    comp[u] = current_comp
                    stack.append(u)
        current_comp += 1

# Строим "групповой граф" и считаем, какие группы недостижимы
indeg = [0] * current_comp

for v in range(1, n + 1):
    for u in g[v]:
        if comp[v] != comp[u]:
            indeg[comp[u]] += 1

# Считаем, сколько групп недостижимы из столицы
capital_comp = comp[1]
answer = sum(1 for c in range(current_comp) if c != capital_comp and indeg[c] == 0)

# Выводим результат
print(f"Минимальное количество дополнительных маршрутов: {answer}")
