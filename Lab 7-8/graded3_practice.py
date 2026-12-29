

def alpha_beta(depth,index,isMax,leafs,alpha,beta):

    if depth==3:
        return leafs[index];

    if isMax:
        best=-1000

        for i in range(0,2):
            value=alpha_beta(depth+1,(index*2)+i,False,leafs,alpha,beta)

            best=max(best,value)
            alpha=max(best,alpha)

            if alpha>=beta:
                print("Alpha >= beta , pruning at alpha at depth ",depth," at index: ",index);
                break
        return best

    else:
        best=1000

        for i in range(0,2):
            value=alpha_beta(depth+1,(index*2)+i,True,leafs,alpha,beta)

            best=min(best,value)
            beta=min(best,beta)

            if alpha>=beta:
                print("Alpha >= beta , pruning at beta at depth ",depth," at index: ",index);
                break
        return best




alpha=-1000
beta=1000
leafs=[-3,-2,4,5,2,-6,9,7]
print("Optimal Value is:",alpha_beta(0,0,True,leafs,alpha,beta))















    
import random

chromosomes = ["010101", "110001", "000101", "101100"]

generations = 10

mutation_rate = 0.1


for g in generations:

    decimal_values=[]

    for i in range(0,len(chromosomes)):
        decimal_values.append(int(chromosomes[i],2))

    fitness_values=[]

    for i in range(0,len(fitness_values)):
        raw=((decimal_values[i]/63)*100)
        fitness_values.append(raw)

    best_fitness=max(fitness_values)
    best_index=fitness_values.index(best_fitness)
    best_chromosome=chromosomes[best_index]


    selection_probability=[]

    for i in range(0,len(fitness_values)):
        selection_probability.append(fitness_values[i]/sum(fitness_values))

    selected_parents=random.choices(chromosomes,weights=selection_probability,k=2)

    parent1,parent2=selected_parents

    crossover_point=random.randint(1,len(parent1)-1)

    child1=parent1[:crossover_point]+parent2[crossover_point:]
    child2=parent2[:crossover_point]+parent1[crossover_point:]

    def mutate(chromosome):
        c=list(chromosome)

        for i in range(0,len(c)):
            if random.random()<mutation_rate:
                if c[i]=='0':
                    c[i]='1'
                else:
                    c[i]='0'
        return "".join(c)

    child1=mutate(child1)
    child2=mutate(child2)


    for i in range(0,len(fitness_values)):
        for j in range(i+1,len(fitness_values)):
            if fitness_values[i]<fitness_values[j]:
                fitness_values[i],fitness_values[j]=fitness_values[j],fitness_values[i]
                chromosomes[i],chromosomes[j]=chromosomes[j],chromosomes[i]

    chromosomes.pop()
    chromosomes.pop()

    chromosomes.append(child1)
    chromosomes.append(child2)
