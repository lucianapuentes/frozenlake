from gymnasium.envs.registration import register

register(
    id="frozen_env/GridWorld-v0",
    entry_point="frozen_env.envs:GridWorldEnv",
)
