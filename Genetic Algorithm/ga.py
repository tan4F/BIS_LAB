
from random import Random

rng = Random(42)

def fitness(x):
    return -x * x + 10 * x

def select_parent(population):
    return max(rng.sample(population, 3), key=fitness)

population = [rng.uniform(0, 10) for _ in range(10)]

for generation in range(1, 101):
    next_population = [max(population, key=fitness)]

    while len(next_population) < len(population):
        a, b = (select_parent(population) for _ in range(2))

        child = (a + b) / 2 if rng.random() < 0.8 else a

        if rng.random() < 0.1:
            child += rng.gauss(0, 0.5)

        next_population.append(max(0, min(10, child)))

    population = next_population

    if generation in (1, 50, 100):
        print(f'Generation {generation:3}: fitness = '
              f'{fitness(max(population, key=fitness)):.8f}')

best = max(population, key=fitness)

print(f'Best x : {best:.6f}')
print(f'Best fitness: {fitness(best):.8f}')
