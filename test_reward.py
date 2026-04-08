from reward import compute_reward

def test_good_action():
    prev = {"missing_values": 0.45, "outliers": 0.05, "duplicates": 0.05,
            "correlation_score": 0.75, "accuracy": 0.60}
    new  = {"missing_values": 0.05, "outliers": 0.05, "duplicates": 0.05,
            "correlation_score": 0.75, "accuracy": 0.76}
    r = compute_reward({"action_type": "fill_missing_mean"}, prev, new, steps_taken=1, done=False)
    assert r > 0.05, f"Good action should score > 0.05, got {r}"
    print(f"Good action reward: {r}")

def test_bad_action():
    prev = {"missing_values": 0.45, "outliers": 0.05, "duplicates": 0.05,
            "correlation_score": 0.75, "accuracy": 0.60}
    new  = {"missing_values": 0.44, "outliers": 0.05, "duplicates": 0.05,
            "correlation_score": 0.75, "accuracy": 0.60}
    r = compute_reward({"action_type": "remove_outliers"}, prev, new, steps_taken=1, done=False)
    assert r <= 0.05, f"Wrong action should score <= 0.05, got {r}"
    print(f"Bad action reward: {r}")

def test_done_bonus():
    prev = {"missing_values": 0.05, "outliers": 0.05, "duplicates": 0.05,
            "correlation_score": 0.80, "accuracy": 0.78}
    new  = {"missing_values": 0.02, "outliers": 0.02, "duplicates": 0.02,
            "correlation_score": 0.85, "accuracy": 0.83}
    r = compute_reward({"action_type": "normalize"}, prev, new, steps_taken=5, done=True)
    assert r > 0.05, f"Completion bonus should push score high, got {r}"
    print(f"Done bonus reward: {r}")

if __name__ == "__main__":
    test_good_action()
    test_bad_action()
    test_done_bonus()
    print("All tests passed.")