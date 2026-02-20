import re #Regular expression library 
#(Regular expression is important in Cybersecurity for log analysis or data filter)

# Function to check the strength of password
def check_password_strength(password):
    strength = 0 # Variable to store the strength score (starts at 0)
    feedback = []  # List to store suggestions for improving password

    if len(password) >= 8:  # Check if password length is at least 8 characters
        strength += 1 # Increase strength score if condition is met
    else: # Add suggestion
        feedback.append("Password is too short (minimum 8 characters).")

    # Check if password contains at least one uppercase letter (A-Z)
    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        feedback.append("Add at least one uppercase letter (A-Z).")
    
    # Check if password contains at least one lowercase letter (a-z)
    if re.search(r"[a-z]", password):
        strength += 1
    else:
        feedback.append("Add at least one lowercase letter (a-z).")
    
    # Check if password contains at least one digit (0-9)
    if re.search(r"\d", password):
        strength += 1
    else:
        feedback.append("Add at least one number (0-9).")
    
    # Check if password contains at least one special character
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1
    else:
        feedback.append("Add at least one special character (e.g. !@#$).")

    print("\n--- Password Analysis ---")  # Prints a heading for results
    
    # Determine password strength level based on score
    if strength == 5:
        print("Strength: STRONG (5/5) ✅") # All conditions met
    elif 3 <= strength < 5:
        print(f"Strength: MEDIUM (3/4) ⚠️") # Some conditions met
    else:
        print(f"Strength: WEAK (1/2) ❌") # Few conditions met
    
    # If there are suggestions stored in feedback list
    if feedback:
        print("Suggestions to improve:") # Print heading
        for item in feedback: # Loop through each suggestion
            print(f"- {item}") # Print each suggestion with a dash

# This ensures the code runs only when the file is executed directly
if __name__ == "__main__":
    user_pass = input("Enter a password to check its strength: ") # Ask user to enter password
    check_password_strength(user_pass) # Call the function with user input
