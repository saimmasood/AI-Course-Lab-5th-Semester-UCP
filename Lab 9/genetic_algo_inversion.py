
import random

# Initial population
chromosomes = ["010101", "110001", "000101", "101100"]

# Step 0: Invert all initial chromosomes
inverted_chromosomes = []

for x in chromosomes:

    new_chromosome = ""

    for bit in x:

        if bit == '0':
            new_chromosome += '1'
        else:
            new_chromosome += '0'

    inverted_chromosomes.append(new_chromosome)

chromosomes = inverted_chromosomes

print("Initial Inverted Population:", chromosomes)

# Number of generations
generations = 10

# Probability of mutation
mutation_rate = 0.1

# Genetic Algorithm Loop
for generation in range(generations):

    # Step 1: Convert Binary to Decimal
    decimal_values = []

    for x in chromosomes:
        decimal_values.append(int(x, 2))

    # Step 2: Calculate Fitness Values
    fitness_values = []

    for x in decimal_values:
        raw_fitness = (x / 63) * 100
        fitness_values.append(raw_fitness)

    # Step 3: Find Best Chromosome
    best_fitness = max(fitness_values)
    best_index = fitness_values.index(best_fitness)
    best_chromosome = chromosomes[best_index]

    worst_fitness = min(fitness_values)
    worst_index = fitness_values.index(worst_fitness)
    worst_chromosome = chromosomes[worst_index]

    

    print(
        f"Generation {generation}: "
        f"Best Fitness = {best_fitness}, "
        f"Best Chromosome = {best_chromosome}, "
        f"Worst Fitness = {worst_fitness}, "
        f"Worst Chromosome = {worst_chromosome}"
    )
    


    # Step 4: Selection
    selection_probs = []

    for x in fitness_values:
        selection_probs.append(x / sum(fitness_values))

    selected_parents = random.choices(
        chromosomes,
        weights=selection_probs,
        k=2
    )

    # Step 5: Crossover
    parent1, parent2 = selected_parents

    crossover_point = random.randint(1, len(parent1) - 1)

    child1 = parent1[:crossover_point] + parent2[crossover_point:]
    child2 = parent2[:crossover_point] + parent1[crossover_point:]

    # Step 6: Mutation
    def mutate(chromosome):

        chromosome_list = list(chromosome)

        for i in range(len(chromosome_list)):

            if random.random() < mutation_rate:

                if chromosome_list[i] == '0':
                    chromosome_list[i] = '1'
                else:
                    chromosome_list[i] = '0'

        return ''.join(chromosome_list)

    child1 = mutate(child1)
    child2 = mutate(child2)

    # Step 7: Replacement
    chromosomes_with_fitness = list(zip(chromosomes, fitness_values))

    chromosomes_with_fitness.sort(
        key=lambda x: x[1],
        reverse=True
    )

    sorted_chromosomes = []

    for x, y in chromosomes_with_fitness:
        sorted_chromosomes.append(x)

    chromosomes = sorted_chromosomes[:-2] + [child1, child2]
