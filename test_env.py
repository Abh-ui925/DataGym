from env.environment import DataPipelineEnv

env = DataPipelineEnv()
state = env.reset()

for i in range(5):
    state, reward, done, _ = env.step("drop_missing")
    print(state, reward)