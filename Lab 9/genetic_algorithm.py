# Python Genetic Algorithm

import random

# Initial population (chromosomes represented as binary strings)
chromosomes = ["010101", "110001", "000101", "101100"]

# Number of generations to evolve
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
    # Fitness = (decimal value / 63) * 100
    fitness_values = []

    for x in decimal_values:
        raw_fitness = (x / 63) * 100
        fitness_values.append(raw_fitness)

    # Step 3: Find Best Chromosome
    best_fitness = max(fitness_values)
    best_index = fitness_values.index(best_fitness)
    best_chromosome = chromosomes[best_index]

    print(
        f"Generation {generation}: "
        f"Best Fitness = {best_fitness}, "
        f"Best Chromosome = {best_chromosome}"
    )

    # Step 4: Selection
    # Roulette Wheel Selection
    selection_probs = []

    for x in fitness_values:
        selection_probs.append(x / sum(fitness_values))

    selected_parents = random.choices(
        chromosomes,
        weights=selection_probs,
        k=2
    )

    # Step 5: Crossover
    # Single-Point Crossover
    parent1, parent2 = selected_parents

    crossover_point = random.randint(1, len(parent1) - 1)

    child1 = parent1[:crossover_point] + parent2[crossover_point:]
    child2 = parent2[:crossover_point] + parent1[crossover_point:]

    # Step 6: Mutation
    def mutate(chromosome):

        chromosome_list = list(chromosome)

        for i in range(len(chromosome_list)):

            if random.random() < mutation_rate:

                # Flip the bit
                if chromosome_list[i] == '0':
                    chromosome_list[i] = '1'
                else:
                    chromosome_list[i] = '0'

        return ''.join(chromosome_list)

    # Apply mutation
    child1 = mutate(child1)
    child2 = mutate(child2)

    # Step 7: Replacement
    # Keep Best Chromosomes + New Children
    chromosomes_with_fitness = list(zip(chromosomes, fitness_values))

    # Sort by fitness (descending)
    chromosomes_with_fitness.sort(
        key=lambda x: x[1],
        reverse=True
    )

    sorted_chromosomes = []

    for x, y in chromosomes_with_fitness:
        sorted_chromosomes.append(x)

    # Replace weakest chromosomes with children
    chromosomes = sorted_chromosomes[:-2] + [child1, child2]




















    import random

chromosomes = ["010101", "110001", "000101", "101100"]

generations = 10

mutation_rate = 0.1

for generation in range(generations):

    decimal_values = []

    for x in chromosomes:
        decimal_values.append(int(x, 2))

    fitness_values = []

    for x in decimal_values:
        raw_fitness = (x / 63) * 100
        fitness_values.append(raw_fitness)

    best_fitness = max(fitness_values)
    best_index = fitness_values.index(best_fitness)
    best_chromosome = chromosomes[best_index]

    print(
        f"Generation {generation}: "
        f"Best Fitness = {best_fitness}, "
        f"Best Chromosome = {best_chromosome}"
    )

    selection_probs = []

    for x in fitness_values:
        selection_probs.append(x / sum(fitness_values))

    selected_parents = random.choices(
        chromosomes,
        weights=selection_probs,
        k=2
    )

    parent1, parent2 = selected_parents

    crossover_point = random.randint(1, len(parent1) - 1)

    child1 = parent1[:crossover_point] + parent2[crossover_point:]
    child2 = parent2[:crossover_point] + parent1[crossover_point:]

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

    # chromosomes_with_fitness = list(zip(chromosomes, fitness_values))

    # chromosomes_with_fitness.sort(
    #     key=lambda x: x[1],
    #     reverse=True
    # )

    # sorted_chromosomes = []

    # for x, y in chromosomes_with_fitness:
    #     sorted_chromosomes.append(x)

    # chromosomes = sorted_chromosomes[:-2] + [child1, child2]


    for i in range(len(fitness_values)):
        for j in range(i + 1, len(fitness_values)):

            if fitness_values[i] < fitness_values[j]:
                fitness_values[i], fitness_values[j] = fitness_values[j], fitness_values[i]
                chromosomes[i], chromosomes[j] = chromosomes[j], chromosomes[i]

    chromosomes = chromosomes[:-2]
    chromosomes.append(child1)
    chromosomes.append(child2)