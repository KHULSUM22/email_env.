def baseline_model(email_text):
    # Your keyword logic
    spam_keywords = ["win", "free", "offer", "money", "claim"]
    
    for word in spam_keywords:
        if word in email_text.lower():
            return "spam"
            
    return "not spam"
