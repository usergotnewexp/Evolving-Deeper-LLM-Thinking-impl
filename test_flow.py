import random
from mind_evolution import CognitiveEvolution

def mock_llm(prompt: str) -> str:
    """Deterministically returns a string based on the prompt type."""
    if "Analyze the following solution" in prompt:
        return "CRITIQUE: Use more metaphors."
    if "improve a solution" in prompt:
        return "REFINED: AI is like a silicon brain."
    if "Combine the following two" in prompt:
        return "CROSSOVER: AI brain with silicon heart."
    if "Introduce small, random" in prompt:
        return "MUTATION: AI brain with quantum heart."
    return "INITIAL: AI is cool."

def mock_fitness(solution: str) -> float:
    """Score based on length + presence of keywords."""
    score = len(solution)
    if "quantum" in solution:
        score += 50
    return float(score)

def test_cognitive_evolution():
    print("Starting Verification Test...")
    
    engine = CognitiveEvolution(
        llm=mock_llm,
        fitness_func=mock_fitness,
        problem_description="Test Problem",
        num_islands=2,
        population_size=3,
        generations=2,
        migration_interval=1,
        debug=True
    )
    
    best = engine.evolve()
    print(f"\nFinal Best Solution: {best}")
    print("Verification Complete.")

if __name__ == "__main__":
    test_cognitive_evolution()
