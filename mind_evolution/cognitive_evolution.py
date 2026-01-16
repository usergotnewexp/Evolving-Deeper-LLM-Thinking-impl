from __future__ import annotations
import random
import time
from typing import Callable, List, Optional, Tuple, Any

from mind_evolution.prompts import (
    CRITIC_PROMPT,
    AUTHOR_PROMPT,
    CROSSOVER_PROMPT,
    MUTATION_PROMPT,
    INITIALIZATION_PROMPT
)

# Type definitions
Solution = str
Population = List[Solution]
FitnessFunc = Callable[[Solution], float]
LLMFunc = Callable[[str], str]

class CognitiveEvolution:
    """
    Cognitive Evolution: An evolutionary algorithm for LLM thought processes.
    
    This class implements an 'Island Model' genetic algorithm where multiple
    sub-populations (islands) evolve independently and exchange solutions (migration).
    It also features 'Refinement through Critical Conversation' (RCC) for creating
    high-quality initial populations.
    """

    def __init__(
        self,
        llm: LLMFunc,
        fitness_func: FitnessFunc,
        problem_description: str,
        num_islands: int = 4,
        population_size: int = 10,
        generations: int = 10,
        migration_interval: int = 3,
        num_migrants: int = 2,
        mutation_rate: float = 0.2,
        crossover_rate: float = 0.6,
        rcc_turns: int = 2,
        debug: bool = True
    ):
        """
        Initialize the Cognitive Evolution engine.

        Args:
            llm: Function that takes a prompt string and returns a response string.
            fitness_func: Function that takes a solution string and returns a numerical score.
            problem_description: The problem statement to solve.
            num_islands: Number of parallel islands (sub-populations).
            population_size: Size of population per island.
            generations: Number of evolutionary generations.
            migration_interval: Generations between migration events.
            num_migrants: Number of solutions to swap during migration.
            mutation_rate: Probability of mutation.
            crossover_rate: Probability of crossover.
            rcc_turns: Number of Author-Critic turns during initialization (RCC).
            debug: Print progress to console.
        """
        self.llm = llm
        self.fitness_func = fitness_func
        self.problem_description = problem_description
        self.num_islands = num_islands
        self.population_size = population_size
        self.generations = generations
        self.migration_interval = migration_interval
        self.num_migrants = num_migrants
        self.mutation_rate = mutation_rate
        self.crossover_rate = crossover_rate
        self.rcc_turns = rcc_turns
        self.debug = debug
        
        # State
        self.islands: List[Population] = []
        self.island_fitness: List[List[float]] = []

    def log(self, msg: str):
        if self.debug:
            print(f"[CognitiveEvolution] {msg}")

    def call_llm(self, prompt: str) -> str:
        """Helper to call LLM and handle potential errors gracefully."""
        try:
            return self.llm(prompt).strip()
        except Exception as e:
            self.log(f"LLM Call Failed: {e}")
            return ""

    def _rcc_refinement(self, initial_solution: str) -> str:
        """
        Refinement through Critical Conversation (RCC).
        Alternates between Critic and Author to improve a solution.
        """
        current_solution = initial_solution
        for i in range(self.rcc_turns):
            # Critic Step
            critic_prompt = CRITIC_PROMPT.format(
                problem_description=self.problem_description,
                solution=current_solution
            )
            critique = self.call_llm(critic_prompt)
            
            # Author Step
            author_prompt = AUTHOR_PROMPT.format(
                problem_description=self.problem_description,
                solution=current_solution,
                critique=critique
            )
            refined = self.call_llm(author_prompt)
            if refined:
                current_solution = refined
        
        return current_solution

    def initialize_population(self):
        """Generates initial populations for all islands using RCC."""
        self.log("Initializing population with RCC...")
        self.islands = []
        for i in range(self.num_islands):
            island_pop = []
            for j in range(self.population_size):
                # Generate base draft
                init_prompt = INITIALIZATION_PROMPT.format(
                    problem_description=self.problem_description
                )
                draft = self.call_llm(init_prompt)
                
                # Refine with RCC
                refined_solution = self._rcc_refinement(draft)
                island_pop.append(refined_solution)
            self.islands.append(island_pop)
            self.log(f"Island {i+1} initialized.")

    def evaluate_island(self, island_idx: int):
        """Calculates fitness for all individuals in an island."""
        scores = []
        for sol in self.islands[island_idx]:
            try:
                score = self.fitness_func(sol)
            except Exception as e:
                self.log(f"Fitness Eval Failed: {e}")
                score = 0.0
            scores.append(score)
        self.island_fitness[island_idx] = scores

    def select_parents(self, island_idx: int) -> Tuple[str, str]:
        """Tournament selection to pick two parents."""
        pop = self.islands[island_idx]
        scores = self.island_fitness[island_idx]
        
        def tournament():
            # Pick k random candidates
            k = min(3, len(pop))
            indices = random.sample(range(len(pop)), k)
            best_idx = max(indices, key=lambda i: scores[i])
            return pop[best_idx]
            
        return tournament(), tournament()

    def crossover(self, parent1: str, parent2: str) -> str:
        """LLM-based crossover."""
        prompt = CROSSOVER_PROMPT.format(
            problem_description=self.problem_description,
            parent_1=parent1,
            parent_2=parent2
        )
        return self.call_llm(prompt)

    def mutate(self, solution: str) -> str:
        """LLM-based mutation."""
        prompt = MUTATION_PROMPT.format(
            problem_description=self.problem_description,
            solution=solution
        )
        return self.call_llm(prompt)

    def migrate(self):
        """Exchange top solutions between islands."""
        self.log("Migrating individuals between islands...")
        # Get best from each island
        bests = []
        for i in range(self.num_islands):
            best_idx = self.island_fitness[i].index(max(self.island_fitness[i]))
            bests.append(self.islands[i][best_idx])
            
        # Rotate bests: Island i gets best from Island i-1
        for i in range(self.num_islands):
            incoming_best = bests[(i - 1) % self.num_islands]
            # Replace worst in current island
            worst_idx = self.island_fitness[i].index(min(self.island_fitness[i]))
            self.islands[i][worst_idx] = incoming_best

    def evolve(self) -> Solution:
        """Main evolutionary loop."""
        if not self.islands:
            self.initialize_population()
        
        # Initial evaluation
        self.island_fitness = [[] for _ in range(self.num_islands)]
        for i in range(self.num_islands):
            self.evaluate_island(i)
            
        best_global_solution = ""
        best_global_score = float('-inf')

        for gen in range(self.generations):
            self.log(f"--- Generation {gen + 1}/{self.generations} ---")
            
            # 1. Evolution per Island
            for i in range(self.num_islands):
                new_island_pop = []
                # Elitism: keep best
                best_idx = self.island_fitness[i].index(max(self.island_fitness[i]))
                best_sol = self.islands[i][best_idx]
                best_score = self.island_fitness[i][best_idx]
                new_island_pop.append(best_sol)
                
                # Check global best
                if best_score > best_global_score:
                    best_global_score = best_score
                    best_global_solution = best_sol
                    self.log(f"New Global Best Found: {best_score}")

                # Generate rest of population
                while len(new_island_pop) < self.population_size:
                    if random.random() < self.crossover_rate:
                        p1, p2 = self.select_parents(i)
                        offspring = self.crossover(p1, p2)
                    else:
                        p1, _ = self.select_parents(i)
                        offspring = p1
                    
                    if random.random() < self.mutation_rate:
                        offspring = self.mutate(offspring)
                        
                    new_island_pop.append(offspring)
                
                self.islands[i] = new_island_pop
                self.evaluate_island(i)

            # 2. Migration
            if (gen + 1) % self.migration_interval == 0:
                self.migrate()
                # Re-evaluate after migration (strict) or assume fitness travels (lazy)
                # We'll re-evaluate next loop or just assume the migrated one is good.
                # Simplest is to just update fitness list for migrated spots.
                for i in range(self.num_islands):
                   self.evaluate_island(i)

        return best_global_solution
