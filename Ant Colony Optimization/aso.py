
from random import Random

rng = Random(42)

cities = 'ABCD'

distance = [
    [0, 40, 25, 35],
    [40, 0, 30, 25],
    [25, 30, 0, 50],
    [35, 25, 50, 0]
]

n = len(cities)
pheromone = [[0.1] * n for _ in range(n)]

best_length = float('inf')
best_tour = []

for iteration in range(1, 41):
    tours = []

    for _ in range(10):
        start = rng.randrange(n)
        tour = [start]
        unvisited = [i for i in range(n) if i != start]

        while unvisited:
            i = tour[-1]

            weights = [
                pheromone[i][j] / distance[i][j]**2
                for j in unvisited
            ]

            city = rng.choices(unvisited, weights=weights)[0]
            unvisited.remove(city)
            tour.append(city)

        tour.append(start)

        length = sum(
            distance[a][b] for a, b in zip(tour, tour[1:])
        )

        tours.append((tour, length))

        if length < best_length:
            best_tour, best_length = tour, length

    for row in pheromone:
        for j in range(n):
            row[j] *= 0.5

    for tour, length in tours:
        for a, b in zip(tour, tour[1:]):
            pheromone[a][b] += 1 / length
            pheromone[b][a] += 1 / length

cycle = best_tour[:-1]
pivot = cycle.index(0)
cycle = cycle[pivot:] + cycle[:pivot] + [0]

print('Best route : ' + ' -> '.join(cities[i] for i in cycle))
print(f'Total distance: {best_length} km')
