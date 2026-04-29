import MinesweeperAI as mine
import pygad
import logging
import numpy

logger = logging.getLogger("logThing")

filename = "Output.txt"
filer = logging.FileHandler(filename)
filer.setLevel("DEBUG")
filer.setFormatter(logging.Formatter(("%(levelname)s: %(message)s"),"%(m)s-%(d)s: %(H)s:%(M)s:%(S)s"))
logger.addHandler(filer)

streamer = logging.StreamHandler()
streamer.setLevel("INFO")
streamer.setFormatter(logging.Formatter("%(levelname)s: %(message)s","%(m)s-%(d)s: %(H)s:%(M)s:%(S)s"))
logger.addHandler(streamer)

# logger.exception("Bail Loser")
#For sake of simplification, 

#Pygad Stuff - - - - - - - - Here - - - - - - - - - - - - - - - - - - - - - - - 

target = 54
nums = [5.0, 4.2, 3.1, 9.0]
def fitness_func(ga_inst,sol,sol_indx):
    value = numpy.sum(nums*sol)
    fit = 1.0/numpy.abs(target-value)
    print("success")
    return fit
def mineFitness(ga_inst,sol,sol_indx):
    score = mine.AIGameplay(int(sol[0]),sol[1],40)
    return score[0]+5000*score[1]

num_gens = 50
num_parents_mating = 4

init_low = -5
init_high = 5

fitness_function = None
fitness_batch_size = 1

init_population = None
sol_per_pop = 8
num_genes = 2
gene_type = [int,float]

parent_selection = "sss"

crossover_type = "uniform"
crossover_prob = 0.2

mutation_type = "random"
mutation_prob = None
mutation_percent_genes = 10
mutation_num_genes = None
random_mutation_min_val = -5.0
random_mutation_max_val = 5.0

gene_space = None

on_start = None
on_fitness=None
on_parents=None
on_crossover=None
def onGen(ga_inst):
    print("Generation: ", ga_inst.generations_completed)
    print("Best Fitness: ",ga_inst.best_solution()[1])
on_generation=onGen
on_stop = None
on_mutation = None


ga_instance = pygad.GA(num_generations=num_gens,
                       num_parents_mating=num_parents_mating,
                       fitness_func=mineFitness,
                       sol_per_pop=sol_per_pop,
                       num_genes=num_genes,
                       init_range_low=init_low,
                       init_range_high=init_high,
                       parent_selection_type=parent_selection,
                       keep_parents=1,
                       crossover_type=crossover_type,
                       crossover_probability=crossover_prob,
                       mutation_type=mutation_type,
                       mutation_percent_genes=mutation_percent_genes,
                       save_solutions=True)

ga_instance.run()
ga_instance.plot_fitness()

filename = "funny"
ga_instance.save(filename)
ga_instance.plot_genes()


