def get_task(level):
    if level == "easy":
        return ["Win a prize now!", "Claim your money", "Free offer today"]
    elif level == "medium":
        return ["Meeting at 5pm", "Project update attached", "Lunch tomorrow?"]
    else: # Hard (Phishing)
        return ["Security Alert: Update your bank password", "Urgent: Tax Refund"]
