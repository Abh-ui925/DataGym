HARD_TASKS = [
    {
        "id": "hard_001",
        "description": "Everything is dirty — must prioritize correctly across 4 steps",
        "initial_state": {
            "step": 0,
            "missing_values": 0.5,
            "duplicates": 0.4,
            "outliers": 0.4,
            "num_features": 20,
            "correlation_score": 0.3,
            "accuracy": 0.6
        },
        "optimal_actions": ["fill_missing_mean", "remove_outliers", "remove_duplicates", "normalize"],
        "expected_min_accuracy": 0.78,
        "difficulty": "hard"
    },
    {
        "id": "hard_002",
        "description": "Feature bloat — must drop wisely without losing too much accuracy",
        "initial_state": {
            "step": 0,
            "missing_values": 0.2,
            "duplicates": 0.2,
            "outliers": 0.2,
            "num_features": 20,
            "correlation_score": 0.25,
            "accuracy": 0.6
        },
        "optimal_actions": ["drop_low_corr_features", "remove_outliers", "fill_missing_mean"],
        "expected_min_accuracy": 0.76,
        "difficulty": "hard"
    },
    {
        "id": "hard_003",
        "description": "Trap: wrong order causes overclean penalty",
        "initial_state": {
            "step": 0,
            "missing_values": 0.3,
            "duplicates": 0.3,
            "outliers": 0.3,
            "num_features": 20,
            "correlation_score": 0.4,
            "accuracy": 0.6
        },
        "optimal_actions": ["remove_duplicates", "fill_missing_mean", "remove_outliers", "encode_categorical"],
        "expected_min_accuracy": 0.77,
        "difficulty": "hard"
    },
]