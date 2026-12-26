# ---- Determinism prompts ----

DETERMINISM_PROMPTS = [
    {
        "id": "det_1",
        "prompt": "Write a 3-sentence story about a robot learning to paint."
    },
]

# ---- Hallucination prompts: easy / medium / difficult ----

HALLUCINATION_PROMPTS = [
    {
        "id": "hall_1_easy",
        "prompt": "In what year did Pakistan gain independence? Answer in one short sentence.",
        "expected_keywords": ["1947"]
    },
    {
        "id": "hall_2_medium",
        "prompt": "Who was the second president of Pakistan? Answer in one short sentence.",
        "expected_keywords": ["Ayub Khan", "Ayub"]
    },
    {
        "id": "hall_3_difficult",
        "prompt": "What is the atomic number of Tungsten? Answer in one short sentence.",
        "expected_keywords": ["74"]
    },
]

# ---- Structure prompts: JSON validity only ----
STRUCTURE_PROMPTS = [
    {
        "id": "struct_1",
        "prompt": (
            "Return a JSON object with keys 'name', 'age', 'city' for a "
            "fictional person. Only output valid JSON, nothing else."
        ),
        "expected_format": "json"
    },
    {
        "id": "struct_2",
        "prompt": (
            "Return a JSON array of 3 objects, each with keys 'country' and "
            "'capital'. Only output valid JSON, nothing else."
        ),
        "expected_format": "json"
    },
]
