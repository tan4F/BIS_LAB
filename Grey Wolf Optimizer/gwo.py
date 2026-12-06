
from random import Random

rng = Random(42)

def fitness(p):
    return sum(x * x for x in p)

def update(wolf, leaders, a):
    result = []

    for i, x in enumerate(wolf):
        estimates = []

        for leader in leaders:
            A = 2 * a * rng.random() - a
            C = 2 * rng.random()

            distance = abs(C * leader[i] - x)
            estimates.append(leader[i] - A * distance)

        result.append(max(-5, min(5, sum(estimates) / 3)))

    return tuple(result)

wolves = [
    tuple(rng.uniform(-5, 5) for _ in range(2))
    for _ in range(12)
]

best = min(wolves, key=fitness)

for iteration in range(1, 81):
    a = 2 * (80 - iteration) / 79

    leaders = sorted(wolves, key=fitness)[:3]

    wolves = [update(wolf, leaders, a) for wolf in wolves]

    alpha = min(wolves, key=fitness)
    best = min(best, alpha, key=fitness)

    if iteration in (1, 40, 80):
        print(f'Iteration {iteration:2}: alpha = {fitness(alpha):.3e}')

print(f'Best (x, y): ({best[0]:.6e}, {best[1]:.6e})')
print(f'Minimum fitness: {fitness(best):.6e}')
