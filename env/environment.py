from env.models import Observation, Action, Reward
import random

class DataPipelineEnv:

    def __init__(self):
        self.max_steps = 10
        self.initial_features = 20
        self.reset()

    def reset(self):
        self.state = Observation(
            step=0,
            missing_values=0.3,
            duplicates=0.1,
            outliers=0.2,
            num_features=20,
            correlation_score=0.5,
            accuracy=0.6
        )
        return self.state.dict()

    def step(self, action: dict):
        action_obj = Action(**action)
        prev_accuracy = self.state.accuracy

        self.apply_action(action_obj.action_type)
        self.update_accuracy()

        reward_obj = self.compute_reward(prev_accuracy)

        self.state.step += 1
        done = self.state.step >= self.max_steps

        return self.state.dict(), reward_obj.value, done, {
            "reward_breakdown": reward_obj.breakdown
        }

    def apply_action(self, action):
        if action == "drop_missing":
            self.state.missing_values *= 0.5
            self.state.num_features -= 1

        elif action == "fill_missing_mean":
            self.state.missing_values *= 0.3

        elif action == "remove_duplicates":
            self.state.duplicates *= 0.2

        elif action == "normalize":
            self.state.correlation_score += 0.05

        elif action == "remove_outliers":
            self.state.outliers *= 0.5

        elif action == "drop_low_corr_features":
            self.state.num_features -= 2
            self.state.correlation_score += 0.1

        elif action == "encode_categorical":
            self.state.correlation_score += 0.03

        # clamp
        self.state.missing_values = max(0, self.state.missing_values)
        self.state.duplicates = max(0, self.state.duplicates)
        self.state.outliers = max(0, self.state.outliers)
        self.state.num_features = max(1, self.state.num_features)

    def update_accuracy(self):
        quality = (
            (1 - self.state.missing_values) +
            (1 - self.state.duplicates) +
            (1 - self.state.outliers) +
            self.state.correlation_score
        ) / 4

        self.state.accuracy = min(1.0, max(0.0, quality))
        


        noise = random.uniform(-0.02, 0.02)
        self.state.accuracy = min(1.0, max(0.0, self.state.accuracy + noise))

    def compute_reward(self, prev_accuracy):
        new_accuracy = self.state.accuracy

        acc_gain = new_accuracy - prev_accuracy
        data_loss = (self.initial_features - self.state.num_features) / self.initial_features

        overclean_penalty = max(0, self.state.correlation_score - 0.9)

        # NEW: penalty if action doesn't improve anything
        unnecessary_action_penalty = 0
        if acc_gain < 0.001:
            unnecessary_action_penalty = 0.02

        reward_value = (
            0.7 * acc_gain
            - 0.15 * data_loss
            - 0.1 * overclean_penalty
            - 0.05 * unnecessary_action_penalty
        )

        breakdown = {
            "accuracy_gain": acc_gain,
            "data_loss_penalty": data_loss,
            "overclean_penalty": overclean_penalty,
            "unnecessary_action_penalty": unnecessary_action_penalty
        }

        return Reward(value=reward_value, breakdown=breakdown)