# our first model run by my fellow...
MODEL_NAME = "llama3.2:3b"   
# this one run by me...
# MODEL_NAME = "qwen2.5:3b"
# ---- Experiment settings ----
N_REPEATS = 3        
MAX_TOKENS = 250       

RESULTS_DIR = "results"

CONFIGS = [
    {"name": "Baseline",   "temperature": 0.7, "top_k": 40,  "top_p": 0.9},
    {"name": "Temp-Low",   "temperature": 0.0, "top_k": 40,  "top_p": 0.9},
    {"name": "Temp-High",  "temperature": 1.0, "top_k": 40,  "top_p": 0.9},
    {"name": "Temp-Full",  "temperature": 1.5, "top_k": 40,  "top_p": 0.9},
    {"name": "TopK-Low",   "temperature": 0.7, "top_k": 10,  "top_p": 0.9},
    {"name": "TopK-High",  "temperature": 0.7, "top_k": 100, "top_p": 0.9},
    {"name": "TopP-Low",   "temperature": 0.7, "top_k": 40,  "top_p": 0.5},
    {"name": "TopP-Full",  "temperature": 0.7, "top_k": 40,  "top_p": 1.0},
]
