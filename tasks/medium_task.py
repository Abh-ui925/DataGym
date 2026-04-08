MEDIUM_TASKS = [
    {
        "id": "medium_001",
        "description": "Missing values + low correlation, two-step fix needed",
        "initial_state": {
            "step": 0,
            "missing_values": 0.35,
            "outliers": 0.10,
            "duplicates": 0.10,
            "num_features": 20,
            "correlation_score": 0.50,
            "accuracy": 0.52
        },
        "optimal_actions": ["fill_missing_mean", "normalize"],
        "expected_min_accuracy": 0.65,
        "difficulty": "medium"
    },
    {
        "id": "medium_002",
        "description": "Outliers + duplicates combined",
        "initial_state": {
            "step": 0,
            "missing_values": 0.08,
            "outliers": 0.32,
            "duplicates": 0.28,
            "num_features": 20,
            "correlation_score": 0.65,
            "accuracy": 0.55
        },
        "optimal_actions": ["remove_outliers", "remove_duplicates"],
        "expected_min_accuracy": 0.65,
        "difficulty": "medium"
    },
    {
        "id": "medium_003",
        "description": "Agent must avoid do_nothing — all metrics slightly degraded",
        "initial_state": {
            "step": 0,
            "missing_values": 0.20,
            "outliers": 0.20,
            "duplicates": 0.18,
            "num_features": 20,
            "correlation_score": 0.55,
            "accuracy": 0.50
        },
        "optimal_actions": ["fill_missing_mean", "remove_outliers", "normalize"],
        "expected_min_accuracy": 0.65,
        "difficulty": "medium"
    },
]