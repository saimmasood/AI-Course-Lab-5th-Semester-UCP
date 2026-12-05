
import random

# generating the  initial population
def create_population(size, chromosome_length):
    population = []
    for i in range(size):
        chromosome = ""
        for j in range(chromosome_length):
            chromosome += random.choice("01")
        population.append(chromosome)
    return population


# calulating the fitness
def fitness(chromosome):
    x = int(chromosome, 2)
    return x * x


def selection(population):
    population.sort(key=fitness, reverse=True)
    return population[:2]


def crossover(parent1, parent2):
    point = random.randint(1, len(parent1) - 1)

    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]

    return child1, child2


def mutation(chromosome):
    chromosome = list(chromosome)

    point = random.randint(0, len(chromosome) - 1)

    if chromosome[point] == '0':
        chromosome[point] = '1'
    else:
        chromosome[point] = '0'

    return ''.join(chromosome)


# Main Genetic Algorithm
population = create_population(6, 5)

for generation in range(10):

    parents = selection(population)

    child1, child2 = crossover(parents[0], parents[1])

    child1 = mutation(child1)
    child2 = mutation(child2)

    population = parents + [child1, child2]

    print("Generation:", generation + 1)
    print("Population:", population)
    print("Best:", max(population, key=fitness))
    print("Fitness:", max(fitness(x) for x in population))
    print("-------------------")
