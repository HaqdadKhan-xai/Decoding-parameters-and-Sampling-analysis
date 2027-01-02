import os
import csv
import ollama

import config
from prompts import DETERMINISM_PROMPTS, HALLUCINATION_PROMPTS, STRUCTURE_PROMPTS

CSV_HEADER = [
    "model", "config_name", "temperature", "top_k", "top_p",
    "prompt_id", "run_number", "raw_output"
]

# ollama calling....
def call_ollama(prompt_text, temperature, top_k, top_p):
    """Send one generation request to the local Ollama server via the ollama library."""
    response = ollama.generate(
        model=config.MODEL_NAME,
        prompt=prompt_text,
        options={
            "temperature": temperature,
            "top_k": top_k,
            "top_p": top_p,
            "num_predict": config.MAX_TOKENS,
        },
    )
    return response["response"].strip()


def ensure_results_dir():
    os.makedirs(config.RESULTS_DIR, exist_ok=True)


def open_csv_writer(filename):
    path = os.path.join(config.RESULTS_DIR, filename)
    file_exists = os.path.isfile(path)
    f = open(path, "a", newline="", encoding="utf-8")
    writer = csv.writer(f)
    if not file_exists:
        writer.writerow(CSV_HEADER)
    return f, writer


def run_category(prompt_list, filename, label):
    print(f"\n=== Running {label} prompts for model: {config.MODEL_NAME} ===")
    f, writer = open_csv_writer(filename)
    try:
        for cfg in config.CONFIGS:
            for p in prompt_list:
                for run_number in range(1, config.N_REPEATS + 1):
                    print(
                        f"[{label}] config={cfg['name']} prompt={p['id']} "
                        f"run={run_number}/{config.N_REPEATS}"
                    )
                    try:
                        output = call_ollama(
                            p["prompt"],
                            cfg["temperature"],
                            cfg["top_k"],
                            cfg["top_p"],
                        )
                    except Exception as e:
                        output = f"__ERROR__: {e}"
                        print(f"  -> error: {e}")

                    writer.writerow([
                        config.MODEL_NAME,
                        cfg["name"],
                        cfg["temperature"],
                        cfg["top_k"],
                        cfg["top_p"],
                        p["id"],
                        run_number,
                        output,
                    ])
                    f.flush()
    finally:
        f.close()


def main():
    ensure_results_dir()

    # Loop 1: Determinism
    run_category(DETERMINISM_PROMPTS, "results_determinism.csv", "determinism")

    # Loop 2: Hallucination
    run_category(HALLUCINATION_PROMPTS, "results_hallucination.csv", "hallucination")

    # Loop 3: Structure
    run_category(STRUCTURE_PROMPTS, "results_structure.csv", "structure")

    print("\nAll done. CSVs are in the 'results/' folder.")
    print("Send these 3 files to your teammate / merge with theirs before running eval.py.")


if __name__ == "__main__":
    main()
