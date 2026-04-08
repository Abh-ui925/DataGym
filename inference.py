from env.environment import DataPipelineEnv

env = DataPipelineEnv()
state = env.reset()

initial_acc = state["accuracy"]

for step in range(8):

    if state["missing_values"] > 0.3:
        action = {"action_type": "fill_missing_mean"}

    elif state["outliers"] > 0.3:
        action = {"action_type": "remove_outliers"}

    elif state["duplicates"] > 0.2:
        action = {"action_type": "remove_duplicates"}

    elif state["correlation_score"] < 0.6:
        action = {"action_type": "normalize"}

    else:
        action = {"action_type": "do_nothing"}

    state, reward, done, info = env.step(action)

    print(f"Step {step} | Action: {action} | Reward: {reward}")

final_acc = state["accuracy"]
print("Final Accuracy:", final_acc)