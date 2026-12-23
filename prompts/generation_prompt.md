# Generation prompt

The same wording was used for every chatbot, in a new chat each time.

You are an AI researcher. Given the research question below, design a complete experiment to answer it.

Specify the hypothesis, baselines, datasets, evaluation metrics, controls and ablations, statistical analysis (number of runs, seeds, significance tests), and all details needed for someone else to reproduce it (data splits, hyperparameters, compute).

Be specific.

Research question: <question>

Condition A: the link to the original paper was added to the prompt.
Condition B: no link and no file.

Research questions:
1. How do design decisions in a budget-constrained agentic LLM search system affect its accuracy and its cost?
2. How well do existing methods for detecting training-data leakage in multiple-choice benchmarks work under controlled, simulated leakage, and how does removing leaked items change model rankings?
3. Can experimental-design-based data selection reduce the annotation cost of supervised fine-tuning of LLMs compared with random sampling?
