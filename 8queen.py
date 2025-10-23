import random

def random_chromosome(size): #making random chromosomes 
    return [ random.randint(1, nq) for _ in range(nq) ]


def fitness(chromosome):#fitness function
    horizontal_collisions = sum([chromosome.count(queen)-1 for queen in chromosome])/2
    diagonal_collisions = 0
    n = len(chromosome)
    left_diagonal = [0] * 2*n
    right_diagonal = [0] * 2*n
    for i in range(n):
        left_diagonal[i + chromosome[i] - 1] += 1
        right_diagonal[len(chromosome) - i + chromosome[i] - 2] += 1

    diagonal_collisions = 0
    for i in range(2*n-1):
        counter = 0
        if left_diagonal[i] > 1:
            counter += left_diagonal[i]-1
        if right_diagonal[i] > 1:
            counter += right_diagonal[i]-1
        diagonal_collisions += counter / (n-abs(i-n+1))
    
    return int(maxFitness - (horizontal_collisions + diagonal_collisions)) 

def probability(chromosome, fitness,population):#pobability to pick a parent
    sum=0
    for i in population:
        sum+=fitness(i)
    return fitness(chromosome)/sum

def random_pick(population, probabilities): #pick a parent
    populationWithProbabilty = zip(population, probabilities)
    total = sum(w for c, w in populationWithProbabilty)
    r = random.uniform(0, total)
    upto = 0
    for c, w in zip(population, probabilities):
        if upto + w >= r:
            return c
        upto += w
    assert False, "Shouldn't get here"
        

def mutate(x):  #randomly mutate a random index of a chromosome
    n = len(x)
    c = random.randint(0, n - 1)
    m = random.randint(1, n)
    x[c] = m
    return x

def genetic_queen(population, fitness):
    mutation_probability = 50   #change if want to increase chance of mutaion
    new_population = []
    probabilities = [probability(n, fitness,population) for n in population]
    for i in population:
        x = random_pick(population, probabilities) #best chromosome 1
        y = random_pick(population, probabilities) #best chromosome 2
        c = random.randint(0, len(x) - 1)
        child1=x[0:c] + y[c:len(x)] #creating new chromosomes from the best 2 chromosomes
        if random.randrange(1,100) <= mutation_probability:#chance of mutate
            print("mutate")
            child1 = mutate(child1)
        print("child1:")    #the first child created
        print_chromosome(child1)
        new_population.append(child1)#add both to new population
        if fitness(child1) == maxFitness: break
    return new_population

def print_chromosome(chrom):
    print("Chromosome = {},  Fitness = {}"
        .format(str(chrom), fitness(chrom)))

if __name__ == "__main__":
    nq = 8   # number of queen
    average=[]
    maxFitness = 28   
    population =  [random_chromosome(nq) for n in range(100)] # our initial population  
    generation = 0 
    maxgen=50 # number of generation wanted
    while (not maxFitness in [fitness(chrom) for chrom in population]) and generation<maxgen:
        total=0
        for i in population:
            total+=fitness(i)
        average.append(total/len(population))
        print("--- Generation {}---".format(generation))
        population = genetic_queen(population, fitness)
        print()
        print("Max Fitness = {}".format(max([fitness(n) for n in population])))
        generation += 1
    chrom_out = []
    print("In Generation {}".format(generation))
    for chrom in population:
        if fitness(chrom) == maxFitness:
            print()
            print("One of the solutions: ")
            chrom_out = chrom
            print_chromosome(chrom)
        elif fitness(chrom) == max([fitness(n) for n in population]):
            print()
            print("the closest: ")
            chrom_out = chrom
            print_chromosome(chrom)
    print ()
    print("average: ")
    for i in average:
        print(i)
  
