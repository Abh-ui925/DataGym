# reward.py
# Member 1's environment.py handles compute_reward internally.
# This file is kept for compatibility only.

def compute_reward(action, prev_state, new_state, steps_taken, done):
    """
    Stub — actual reward is computed inside DataPipelineEnv.compute_reward()
    This is only called by test_reward.py unit tests.
    """
    new_acc  = new_state["accuracy"] if isinstance(new_state, dict) else new_state.accuracy
    prev_acc = prev_state["accuracy"] if isinstance(prev_state, dict) else prev_state.accuracy

    acc_gain = new_acc - prev_acc
    reward = 0.7 * acc_gain
    if done and new_acc >= 0.80:
        reward += 0.05
    return round(reward, 4)