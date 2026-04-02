# env.py
class EmailEnv:
    def __init__(self):
        # Make sure you have a list of emails here!
        self.emails = ["Win money!", "Hello friend", "Free gift"]
        self.current_idx = 0

    def reset(self):
        self.current_idx = 0
        return self.emails[self.current_idx]

    def step(self, action):
        # 1. Calculate reward
        reward = 1.0 if action == "spam" else 0.0 # simplified logic
        
        # 2. Move to next email
        self.current_idx += 1
        
        # 3. CRITICAL: Check if we are at the end
        done = self.current_idx >= len(self.emails)
        
        # 4. Get next observation
        obs = self.emails[self.current_idx] if not done else ""
        
        return obs, reward, done, {}



