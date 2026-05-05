# ============================================================
# SIMPLE Q&A CHATBOT
# ============================================================

# --- STEP 1: Load the Q&A data from the text file ---

def load_qa(filename):
    """
    Opens the txt file and reads all question-answer pairs.
    Returns a dictionary: { "question": "answer", ... }
    """
    qa_dict = {}                          # Empty dictionary to store Q&A pairs

    with open(filename, "r") as file:     # Open the file in read mode
        for line in file:                 # Loop through each line in the file
            line = line.strip()           # Remove spaces/newlines from start and end

            if "|" in line:               # Only process lines that have the "|" separator
                parts = line.split("|")   # Split the line into two parts at "|"
                question = parts[0].strip().lower()   # Left side = question (make lowercase)
                answer   = parts[1].strip()           # Right side = answer

                qa_dict[question] = answer            # Store in dictionary

    return qa_dict                        # Return the filled dictionary


# --- STEP 2: Find the best matching answer ---

def get_answer(user_input, qa_dict):
    """
    Compares the user's input to stored questions.
    Returns the matching answer, or a default "I don't know" message.
    """
    user_input = user_input.strip().lower()   # Clean & lowercase the user's input

    # Exact match: check if the input exactly matches a stored question
    if user_input in qa_dict:
        return qa_dict[user_input]

    # Partial match: check if any stored question appears inside the user's input
    for question in qa_dict:
        if question in user_input:
            return qa_dict[question]

    # No match found
    return "Sorry, I don't know the answer to that. Please ask something else."


# --- STEP 3: Run the chatbot loop ---

def run_chatbot():
    """
    Main function that keeps the chatbot running until the user types 'quit'.
    """
    print("=" * 40)
    print("   Welcome to Mujahid's Q&A Chatbot!")
    print("   Type 'quit' to exit.")
    print("=" * 40)

    qa_data = load_qa("qa_data.txt")      # Load the Q&A file once at startup

    while True:                           # Keep looping forever (until user quits)
        user_input = input("\nYou: ")     # Ask user to type a question

        if user_input.strip().lower() == "quit":   # If user types 'quit', stop
            print("Bot: Goodbye! See you next time.")
            break                         # Exit the loop

        answer = get_answer(user_input, qa_data)   # Find the best answer
        print(f"Bot: {answer}")           # Print the answer


# --- STEP 4: Entry point ---

if __name__ == "__main__":               # Only run when this file is executed directly
    run_chatbot()