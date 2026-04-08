EASY_TASKS = [
    {
        "id": "easy_001",
        "description": "Dataset with high missing values only",
        "initial_state": {
            "step": 0,
            "missing_values": 0.45,
            "outliers": 0.05,
            "duplicates": 0.05,
            "num_features": 20,
            "correlation_score": 0.75,
            "accuracy": 0.60
        },
        "optimal_actions": ["fill_missing_mean"],
        "expected_min_accuracy": 0.72,
        "difficulty": "easy"
    },
    {
        "id": "easy_002",
        "description": "Dataset with high outliers only",
        "initial_state": {
            "step": 0,
            "missing_values": 0.05,
            "outliers": 0.40,
            "duplicates": 0.05,
            "num_features": 20,
            "correlation_score": 0.72,
            "accuracy": 0.58
        },
        "optimal_actions": ["remove_outliers"],
        "expected_min_accuracy": 0.68,
        "difficulty": "easy"
    },
    {
        "id": "easy_003",
        "description": "Dataset with high duplicates only",
        "initial_state": {
            "step": 0,
            "missing_values": 0.04,
            "outliers": 0.06,
            "duplicates": 0.35,
            "num_features": 20,
            "correlation_score": 0.70,
            "accuracy": 0.62
        },
        "optimal_actions": ["remove_duplicates"],
        "expected_min_accuracy": 0.68,
        "difficulty": "easy"
    },
]