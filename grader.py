# grader.py
from env import EmailEnv

def grade_agent(agent_model):
    env = EmailEnv()
    observation = env.reset()
    done = False
    total_reward = 0
    step_count = 0

    # The loop that connects the two
    while not done:
        # 1. Agent makes a choice based on the observation (email text)
        action = agent_model(observation) 
        
        # 2. Environment processes the action
        observation, reward, done, info = env.step(action)
        
        # 3. Collect the reward
        total_reward += reward
        step_count += 1

    # 4. Return the final score (percentage of correct answers)
    if step_count == 0: return 0.0
    return total_reward / step_count

# This allows you to test it locally
if __name__ == "__main__":
    from baseline import baseline_model
    score = grade_agent(baseline_model)
    print(f"Final Agent Score: {score * 100}%")

    # At the bottom of grader.py
if __name__ == "__main__":
    from baseline import baseline_model
    print("--- Starting Grading ---") # This tells us the script is running
    score = grade_agent(baseline_model)
    print(f"Final Agent Score: {score * 100}%")

