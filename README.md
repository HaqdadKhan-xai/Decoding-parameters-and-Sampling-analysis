# LLM Sampling Effects: Determinism, Hallucination & Structure

![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-000000?style=for-the-badge&logo=ollama&logoColor=white)
![Llama](https://img.shields.io/badge/Llama%203.2-3B-0467DF?style=for-the-badge&logo=meta&logoColor=white)
![Qwen](https://img.shields.io/badge/Qwen%202.5-3B-6C3CE9?style=for-the-badge)
![Pandas](https://img.shields.io/badge/Pandas-Data-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Plots-11557C?style=for-the-badge)

A group experiment on how sampling parameters (**temperature, top-k, top-p**) affect the behaviour of small local language models, run offline using [Ollama](https://ollama.com).

We compared **Llama 3.2 3B** and **Qwen 2.5 3B** across 8 sampling configurations, with 3 repeats each, for a total of **288 generations**.

## Team

| Member | GitHub |
|---|---|
| Member 1 | [@HaqdadKhan-xai](https://github.com/HaqdadKhan-xai) |
| Member 2 | [@enamulhaq768-star](https://github.com/enamulhaq768-star) |
| Member 3 | [@hassan84-coder](https://github.com/hassan84-coder) |

## What We Tested

1. **Determinism** - Does the same prompt give the same output on repeated runs?
2. **Hallucination** - Does the model answer factual questions correctly?
3. **Structure** - Does the model return only valid JSON when instructed?

## Sampling Configurations

| Config | Temperature | Top-k | Top-p |
|---|---|---|---|
| Baseline | 0.7 | 40 | 0.9 |
| Temp-Low | 0.0 | 40 | 0.9 |
| Temp-High | 1.0 | 40 | 0.9 |
| Temp-Full | 1.5 | 40 | 0.9 |
| TopK-Low | 0.7 | 10 | 0.9 |
| TopK-High | 0.7 | 100 | 0.9 |
| TopP-Low | 0.7 | 40 | 0.5 |
| TopP-Full | 0.7 | 40 | 1.0 |

## Key Findings

### Determinism
Only **temperature = 0.0** produced repeatable output. Both models scored similarity **1.0** (identical output in all 3 runs), while every other config stayed below **0.17**. Changing top-k or top-p did not make outputs repeatable.

### Hallucination
- Easy question (Pakistan independence year, 1947): both models **100%**
- Difficult question (atomic number of Tungsten, 74): both models **100%**
- Medium question (second president of Pakistan, Ayub Khan): mostly wrong in both models

At temperature 0, both models repeated the same wrong answer every time. Llama kept answering "Asif Ali Zardari" and Qwen kept answering "Ghulam Muhammad".

> Deterministic does not mean correct.

### Structure (JSON Validity)

| Model | struct_1 | struct_2 | Overall |
|---|---|---|---|
| Llama 3.2 3B | 22/24 | 0/24 | 45.8% |
| Qwen 2.5 3B | 24/24 | 18/24 | 87.5% |

Llama usually produced correct JSON but added explanations, Python code and markdown around it, even though the prompt said "Only output valid JSON, nothing else." Qwen followed the instruction much better. The difference between models was bigger than the effect of any sampling parameter.

## Results

![Determinism]

![Hallucination]

![Structure]

## Project Structure

- `config.py` - model name, repeats and sampling configs
- `prompts.py` - determinism, hallucination and structure prompts
- `main.py` - runs the three experiment loops and saves CSVs in `results/`
- `eval.py` - generates evaluation tables and plots from merged CSVs
- `results/` - raw results, evaluation tables and plots

## How to Run

Install Ollama and pull a model:

```bash
ollama pull llama3.2:3b
# or on the second laptop
ollama pull qwen2.5:3b
```

Install dependencies and run:

```bash
pip install ollama pandas matplotlib
python main.py
```

Set `MODEL_NAME` in `config.py` before running. After both laptops finish, merge the CSV files in `results/` and run:

```bash
python eval.py
```

## Limitations

- Only 3 repeats per configuration, so small differences should not be over-interpreted.
- Only 1 prompt per difficulty level. In practice, the "medium" question turned out hardest and the "difficult" question was answered perfectly.
- Determinism similarity is exact-text based, not meaning based.
- JSON scoring is strict: any extra text around the JSON counts as invalid.

## Conclusion

Temperature 0 is the only setting that gives determinism, hallucination depends more on model knowledge than sampling, and Qwen 2.5 3B follows JSON structure instructions far better than Llama 3.2 3B.
