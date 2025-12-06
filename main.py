import networkx as nx
import matplotlib.pyplot as plt
import itertools


G = nx.Graph()

cities = [
    "Мадрид",
    "Барселона",
    "Марсель",
    "Милан",
    "Вена",
    "Прага",
    "Варшава",
    "Вильнюс",
    "Минск",
    "Москва"
]
G.add_nodes_from(cities)

roads_with_distances = [
    ("Мадрид", "Барселона", 620),
    ("Барселона", "Марсель", 520),
    ("Марсель", "Милан", 430),
    ("Милан", "Вена", 880),
    ("Вена", "Прага", 330),
    ("Прага", "Варшава", 680),
    ("Варшава", "Вильнюс", 450),
    ("Вильнюс", "Минск", 190),
    ("Минск", "Москва", 690),
    ("Мадрид", "Марсель", 1050),
    ("Барселона", "Милан", 850),
    ("Милан", "Прага", 770),
    ("Вена", "Варшава", 640),
    ("Прага", "Минск", 1150),
    ("Мадрид", "Милан", 1460),
    ("Марсель", "Вена", 1050),
    ("Варшава", "Москва", 1200),
]
for c1, c2, dist in roads_with_distances:
    G.add_edge(c1, c2, weight=dist)

plt.figure(figsize=(12, 8))
pos = nx.spring_layout(G, seed=42, k=1.5)

nx.draw_networkx_nodes(G, pos, node_color='lightblue', node_size=1200)
nx.draw_networkx_edges(G, pos, width=2, alpha=0.6)
nx.draw_networkx_labels(G, pos, font_size=11, font_weight='bold')

edge_labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=9)

plt.title("Граф: Мадрид → Москва", fontsize=16, fontweight='bold')
plt.axis('off')
plt.tight_layout()
plt.show()

start_city = "Мадрид"
end_city = "Москва"

all_cities = list(G.nodes())
middle_cities = [c for c in all_cities if c not in (start_city, end_city)]

print(f"Всего вершин: {len(all_cities)}")
print(f"Промежуточные вершины ({len(middle_cities)} шт.): {middle_cities}\n")

def find_optimal_path_through_all_cities(graph, start, end, middle_nodes):
    best_path = None
    best_distance = float('inf')

    permutations_list = list(itertools.permutations(middle_nodes))
    print(f"Перестановок: {len(permutations_list)} ({len(middle_nodes)}!)\n")

    for perm in permutations_list:
        path = [start] + list(perm) + [end]

        total = 0
        ok = True
        for i in range(len(path) - 1):
            a, b = path[i], path[i+1]
            if graph.has_edge(a, b):
                total += graph[a][b]["weight"]
            else:
                ok = False
                break

        if ok and total < best_distance:
            best_distance = total
            best_path = path.copy()

    return best_path, best_distance

optimal_path, optimal_distance = find_optimal_path_through_all_cities(
    G, start_city, end_city, middle_cities
)

if not optimal_path:
    print("Маршрут не найден")
    raise SystemExit

print("ОПТИМАЛЬНЫЙ МАРШРУТ:")
print(" → ".join(optimal_path))
print("Длина:", optimal_distance, "км\n")


plt.figure(figsize=(12, 8))

pos = nx.spring_layout(G, seed=42, k=1.5)

nx.draw_networkx_nodes(G, pos, node_color='lightgray', node_size=1000)
nx.draw_networkx_edges(G, pos, width=1.5, alpha=0.3, edge_color='gray')

nx.draw_networkx_nodes(G, pos, nodelist=optimal_path,
                       node_color='red', node_size=1200, alpha=0.85)
nx.draw_networkx_nodes(G, pos, nodelist=[start_city],
                       node_color='green', node_size=1400)
nx.draw_networkx_nodes(G, pos, nodelist=[end_city],
                       node_color='blue', node_size=1400)

path_edges = [(optimal_path[i], optimal_path[i+1]) for i in range(len(optimal_path)-1)]
nx.draw_networkx_edges(G, pos, edgelist=path_edges,
                       width=5, alpha=0.9, edge_color='red')

nx.draw_networkx_labels(G, pos, font_size=11, font_weight='bold')
edge_labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=9)

from matplotlib.patches import Patch
legend_elements = [
    Patch(facecolor='green', label=f'Старт: {start_city}'),
    Patch(facecolor='blue', label=f'Финиш: {end_city}'),
    Patch(facecolor='red', label='Оптимальный путь (10 городов)'),
    Patch(facecolor='lightgray', label='Прочие вершины'),
]
plt.legend(handles=legend_elements, loc='upper left', fontsize=10)

plt.title(f"Оптимальный маршрут: {start_city} → {end_city}\n"
          f"Длина: {optimal_distance} км", fontsize=15, fontweight='bold')
plt.axis('off')
plt.tight_layout()
plt.show()
