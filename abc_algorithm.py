import numpy as np
import random

#  Fonction objectif : Sphere Function (à minimiser)
def objective_function(solution):
    return sum(x**2 for x in solution)

#  Paramètres de l'algorithme ABC
NUM_FOOD_SOURCES = 20       # Nombre de sources de nourriture (mêmes que abeilles ouvrières)
NUM_OBSERVER_BEES = 20      # Nombre d'abeilles observatrices
DIMENSIONS = 5              # Dimension du problème (nombre de variables à optimiser)
LIMIT = 100                 # Limite de stagnation avant remplacement (éclaireuse)
MAX_ITERATIONS = 200        # Nombre total d'itérations
LOWER_BOUND = -10
UPPER_BOUND = 10

#  Initialisation des sources de nourriture
def initialize_sources():
    food_sources = np.random.uniform(LOWER_BOUND, UPPER_BOUND, (NUM_FOOD_SOURCES, DIMENSIONS))
    fitness = np.array([objective_function(source) for source in food_sources])
    trial = np.zeros(NUM_FOOD_SOURCES)
    return food_sources, fitness, trial

#  Génération d'un voisin pour une solution donnée
def generate_neighbor(food_sources, index):
    phi = np.random.uniform(-1, 1, DIMENSIONS)
    k = random.choice([i for i in range(NUM_FOOD_SOURCES) if i != index])
    new_solution = food_sources[index] + phi * (food_sources[index] - food_sources[k])
    new_solution = np.clip(new_solution, LOWER_BOUND, UPPER_BOUND)
    return new_solution

#  Calcul de la probabilité pour la phase observatrice
def calculate_probabilities(fitness):
    inverse_fitness = 1 / (1 + fitness)
    total = np.sum(inverse_fitness)
    probabilities = inverse_fitness / total
    return probabilities

#  Fonction principale de l’algorithme ABC
def artificial_bee_colony():
    food_sources, fitness, trial = initialize_sources()
    best_index = np.argmin(fitness)
    best_solution = food_sources[best_index].copy()
    best_fitness = fitness[best_index]

    for iteration in range(MAX_ITERATIONS):
        #  Phase des abeilles ouvrières
        for i in range(NUM_FOOD_SOURCES):
            new_solution = generate_neighbor(food_sources, i)
            new_fitness = objective_function(new_solution)

            if new_fitness < fitness[i]:
                food_sources[i] = new_solution
                fitness[i] = new_fitness
                trial[i] = 0
            else:
                trial[i] += 1

        #  Phase des abeilles observatrices
        probabilities = calculate_probabilities(fitness)
        for _ in range(NUM_OBSERVER_BEES):
            i = np.random.choice(range(NUM_FOOD_SOURCES), p=probabilities)
            new_solution = generate_neighbor(food_sources, i)
            new_fitness = objective_function(new_solution)

            if new_fitness < fitness[i]:
                food_sources[i] = new_solution
                fitness[i] = new_fitness
                trial[i] = 0
            else:
                trial[i] += 1

        #  Phase des abeilles éclaireuses (remplacement de sources stagnantes)
        for i in range(NUM_FOOD_SOURCES):
            if trial[i] > LIMIT:
                food_sources[i] = np.random.uniform(LOWER_BOUND, UPPER_BOUND, DIMENSIONS)
                fitness[i] = objective_function(food_sources[i])
                trial[i] = 0

        #  Mise à jour du meilleur
        current_best_index = np.argmin(fitness)
        current_best_fitness = fitness[current_best_index]

        if current_best_fitness < best_fitness:
            best_fitness = current_best_fitness
            best_solution = food_sources[current_best_index].copy()

        # Affichage pour suivi
        print(f"Iteration {iteration+1}/{MAX_ITERATIONS} - Best Fitness: {best_fitness:.5f}")

    return best_solution, best_fitness

#  Exécution
if __name__ == "__main__":
    best_sol, best_fit = artificial_bee_colony()
    print("\n Best Solution Found:", best_sol)
    print(" Best Fitness:", best_fit)
