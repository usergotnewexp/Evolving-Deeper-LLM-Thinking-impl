"""
Prompts for the Cognitive Evolution algorithm.
These prompts guide the LLM in various roles: Author, Critic, and Genetic Operator.
"""

CRITIC_PROMPT = """
You are an expert critic. Your task is to analyze the following solution to a problem.
Identify any logical errors, inefficiencies, or missing components.
Provide valid, constructive criticism to help improve the solution.
Be concise and specific.

Problem Description: {problem_description}
Solution to Critique:
{solution}

Critique:
"""

AUTHOR_PROMPT = """
You are an expert content author. Your task is to improve a solution based on the provided critique.
incorporate the feedback to create a more robust, efficient, and correct solution.

Problem Description: {problem_description}
Original Solution:
{solution}

Critique:
{critique}

Refined Solution:
"""

CROSSOVER_PROMPT = """
You are a genetic algorithm operator responsible for Crossover.
Combine the following two parent solutions into a single, novel offspring solution.
Take the best strengths from both parents to create a superior solution.
Do not simply concatenate them; merge their logic or structure intelligently.

Problem Description: {problem_description}
Parent 1:
{parent_1}

Parent 2:
{parent_2}

Offspring Solution:
"""

MUTATION_PROMPT = """
You are a genetic algorithm operator responsible for Mutation.
Introduce small, random, or creative variations to the following solution to explore the search space.
You can optimize a specific part, change the perspective, or try a different approach, but keep the core intent valid.

Problem Description: {problem_description}
Solution to Mutate:
{solution}

Mutated Solution:
"""

INITIALIZATION_PROMPT = """
You are a creative problem solver.
Generate a diverse and valid initial solution for the following problem.

Problem Description: {problem_description}

Solution:
"""
