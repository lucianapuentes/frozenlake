import gymnasium as gym
import map
from gymnasium.envs.toy_text.frozen_lake import generate_random_map
custom_map = map.generate_random_map_custom(size=5, p=0.7)
env=gym.make('FrozenLake-v1', desc=custom_map,  render_mode='human')
print("Número de estados:", env.observation_space.n)
print("Número de acciones:", env.action_space.n)
state = env.reset()
print("Posición inicial del agente:", state[0])
done = truncated = False
i=0
while not (done or truncated):
    action = env.action_space.sample()
    i+=1
    # Acción aleatoria
    next_state, reward, done, truncated, _ = env.step(action)
    print(f"Acción: {action}, Nuevo estado: {next_state}, Recompensa: {reward}")
if not reward == 1.0:
    print(f"¿Ganó? (encontró el objetivo): False")
    print(f"¿Perdió? (se cayó): {done}")
    print(f"¿Frenó? (alcanzó el máximo de pasos posible): {truncated}\n")
else:
    print(f"¿Ganó? (encontró el objetivo): {done}")
    state = next_state