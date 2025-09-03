import re

def check_password_strength(password):
    """
    Assesses the strength of a password based on multiple criteria.

    Args:
        password (str): The password to be checked.

    Returns:
        tuple: A tuple containing the strength score (int) and feedback (list of strings).
    """
    score = 0
    feedback = []

    # Criterion 1: Length
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password must be at least 8 characters long.")

    # Criterion 2: Uppercase letters
    if re.search(r'[A-Z]', password):
        score += 1
    else:
        feedback.append("Password should contain at least one uppercase letter.")

    # Criterion 3: Lowercase letters
    if re.search(r'[a-z]', password):
        score += 1
    else:
        feedback.append("Password should contain at least one lowercase letter.")

    # Criterion 4: Numbers
    if re.search(r'\d', password):
        score += 1
    else:
        feedback.append("Password should contain at least one number.")

    # Criterion 5: Special characters
    if re.search(r'[!@#$%^&*()_+\-=\[\]{};:\'",.<>/?`~|]', password):
        score += 1
    else:
        feedback.append("Password should contain at least one special character.")

    return score, feedback

def main():
    """
    Main function to run the password checker tool.
    """
    print("Welcome to the Password Complexity Checker!")
    print("------------------------------------------")

    while True:
        password = input("Enter a password to check (or type 'q' to quit): ")
        if password.lower() == 'q':
            print("Exiting program. Goodbye!")
            break

        if not password:
            print("Password cannot be empty. Please try again.")
            continue

        score, feedback = check_password_strength(password)

        strength_map = {
            0: "Very Weak",
            1: "Weak",
            2: "Moderate",
            3: "Good",
            4: "Strong",
            5: "Excellent"
        }

        strength = strength_map.get(score, "Unknown")
        
        print("\n--- Password Strength Report ---")
        print(f"Password: {password}")
        print(f"Strength: {strength}")

        if feedback:
            print("\nTo improve your password, consider the following:")
            for item in feedback:
                print(f"  - {item}")
        else:
            print("\nThis is a strong password!")

        print("------------------------------------------\n")

if __name__ == "__main__":
    main()