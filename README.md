# Cognitive Evolution: Advanced LLM Reasoning Engine

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-success)

**Cognitive Evolution** is a sophisticated evolutionary algorithm framework designed to capability-scale Large Language Models (LLMs) at inference time.

Inspired by DeepMind's research paper *Evolving Deeper LLM Thinking* (2025), this project implements a custom, high-performance architecture that allows LLMs to "think" and "evolve" solutions through genetic algorithms, significantly outperforming standard prompting techniques for complex reasoning tasks.

---

## 🚀 Key Innovation

Standard LLMs often struggle with multi-step planning and complex optimization. **Cognitive Evolution** solves this by treating the LLM not just as a text generator, but as a biological operator:

1.  **Thinking as Evolution**: Solutions are treated as DNA.
2.  **Survival of the Fittest**: Multiple solutions compete, and only the best are selected to reproduce.
3.  **Creative Mutation**: The LLM is prompted to creatively mutate and "cross-pollinate" ideas between solutions.

## 🧠 Core Methodologies

This project demonstrates advanced implementation of several cutting-edge AI concepts:

### 🏝️ The Island Model (Parallel Evolution)
Instead of a single chaotic population, the system maintains multiple "Islands" (isolated subpopulations).
*   **Why it matters**: Prevents "groupthink" (premature convergence).
*   **Migration**: Periodically, top-performing solutions "migrate" between islands, spreading successful strategies across the ecosystem.

### 🎭 Refinement through Critical Conversation (RCC)
Before evolution even begins, we implement a multi-agent dialogue system:
*   **The Author**: Proposes a solution.
*   **The Critic**: ruthless analyzes the solution for flaws.
*   **The Loop**: They iterate `N` times before the solution is accepted into the population.
*   **Result**: Higher quality starting points for the genetic algorithm.

---

## 🛠️ Technical Architecture

The library is built with modularity and extensibility in mind:

*   **`CognitiveEvolution`**: The main engine handling the evolutionary loop, island management, and migration protocols.
*   **`GeneticOperators`**: LLM-driven functions that handle *Crossover* (merging two prompts) and *Mutation* (altering a prompt).
*   **`Dependency Injection`**: Agnostic to the underlying LLM provider. Works with OpenAI, Gemini, Anthropic, or local Llama models.

## 💻 Usage Example

```python
from mind_evolution import CognitiveEvolution

# 1. Define your fitness objective (e.g., code correctness, creative scoring)
def code_correctness_scorer(solution: str) -> float:
    # ... implementation ...
    return score

# 2. Initialize the Evolutionary Engine
engine = CognitiveEvolution(
    llm=my_llm_client,
    fitness_func=code_correctness_scorer,
    problem_description="Design a thread-safe memory allocator in C++.",
    num_islands=4,            # Parallel processing
    generations=20,           # Depth of search
    rcc_turns=3               # Initial quality refinement
)

# 3. Evolve superior solutions
best_solution = engine.evolve()
```

## 📄 Reference & Inspiration

This project is a custom implementation based on concepts from:
> *Evolving Deeper LLM Thinking*
> Lee et al., Google DeepMind (2025)

## 📜 Copyright

**Copyright (c) 2026 Aryan**
All rights reserved.
