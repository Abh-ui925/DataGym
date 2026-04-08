from env.environment import DataPipelineEnv
from env.models import Observation


def grade_task(task: dict) -> dict:
    env = DataPipelineEnv()
    env.state = Observation(**task["initial_state"])

    initial_accuracy = env.state.accuracy
    total_reward = 0.0
    steps_used = 0

    for action_type in task["optimal_actions"]:
        state, reward, done, info = env.step({"action_type": action_type})
        total_reward += reward
        steps_used += 1
        if done:
            break

    final_accuracy = state["accuracy"]
    expected_min = task["expected_min_accuracy"]

    accuracy_score   = grade_accuracy(initial_accuracy, final_accuracy, expected_min)
    reward_score     = grade_reward(total_reward)
    efficiency_score = grade_efficiency(steps_used, len(task["optimal_actions"]))

    final_score = round(
        0.5 * accuracy_score +
        0.3 * reward_score +
        0.2 * efficiency_score,
        4
    )

    return {
        "task_id":          task["id"],
        "difficulty":       task["difficulty"],
        "initial_accuracy": round(initial_accuracy, 4),
        "final_accuracy":   round(final_accuracy, 4),
        "expected_min":     expected_min,
        "passed":           final_accuracy >= expected_min,
        "accuracy_score":   round(accuracy_score, 4),
        "reward_score":     round(reward_score, 4),
        "efficiency_score": round(efficiency_score, 4),
        "final_score":      final_score,
        "total_reward":     round(total_reward, 4),
        "steps_used":       steps_used,
    }


def grade_accuracy(initial: float, final: float, expected_min: float) -> float:
    if final >= expected_min:
        return 1.0
    gap = expected_min - initial
    if gap <= 0:
        return 1.0
    achieved = max(0.0, final - initial)
    return round(min(achieved / gap, 1.0), 4)


def grade_reward(total_reward: float) -> float:
    return round(min(max(total_reward / 0.5, 0.0), 1.0), 4)


def grade_efficiency(steps_used: int, optimal_steps: int) -> float:
    if steps_used <= optimal_steps:
        return 1.0
    extra = steps_used - optimal_steps
    return round(max(0.0, 1.0 - extra * 0.2), 4)