import re
import random
import string
import pandas as pd

from nltk.stem import PorterStemmer

# Conversation state
last_tag = None
expected_options = None

# User memory
user_memory = {
    "name": None
}

# Intent and response mappings
rgx2int = {}
int2res = {}

# Text preprocessing
stemmer = PorterStemmer()

# Load chatbot intents
intents_df = pd.read_json("intents.json")

# Map patterns to intents and intents to responses
for intent in intents_df["intents"]:
    tag = intent["tag"]
    patterns = intent["patterns"]
    responses = intent["responses"]

    if patterns:
        regex_pattern = r"|".join(patterns)
        rgx2int[regex_pattern] = tag

    int2res[tag] = responses

# Text preprocessing
def preprocess_text(text):
    # Convert to lowercase
    text = text.lower()

    # Remove punctuation
    text = text.translate(str.maketrans("", "", string.punctuation))

    # Split text into individual words
    tokens = text.split()

    # Apply stemming
    stemmed = [stemmer.stem(w) for w in tokens]

    return " ".join(stemmed)


# Generate chatbot response
def generate_response(user_input):
    global expected_options, last_tag, user_memory

    original_input = user_input.strip().lower()

    # PRIORITY 1: Enforce expected options
    if expected_options is not None:
        if original_input not in expected_options:
            return None, None

        if original_input in ["yes", "yeah", "yep"]:
            expected_options = None
            response = random.choice(int2res["conclusion_yes"])
            return response, "conclusion_yes"

        if original_input in ["maybe", "not sure"]:
            expected_options = None
            response = random.choice(int2res["conclusion_maybe"])
            return response, "conclusion_maybe"

        if original_input in ["no", "nope", "not really"]:
            expected_options = None
            response = random.choice(int2res["conclusion_no"])
            return response, "conclusion_no"

        # Handle other enforced options
        option_to_tag = {
            ("narrow", "stress"): "stress_narrow",
            ("break", "stress"): "stress_break",
            ("tired", "stress_narrow"): "stress_tired",
            ("overwhelmed", "stress_narrow"): "stress_overwhelmed",
            ("rest", "tired"): "tired_rest",
            ("recharge", "tired"): "tired_recharge",
            ("encouragement", "sad"): "sad_encouragement",
            ("distraction", "sad"): "sad_distraction",
            ("carry", "happy"): "happy_carry",
            ("enjoy", "happy"): "happy_enjoy",
        }

        key = (original_input, last_tag)

        if key in option_to_tag:
            tag = option_to_tag[key]
            response = random.choice(int2res[tag])
            expected_options = None
            return response, tag

        return None, None

    # PRIORITY 2: Passive listening
    if last_tag == "conclusion_no":
        response = random.choice(int2res["passive_listening"])
        return response, "passive_listening"

    # PRIORITY 3: Handle yes / maybe / no
    valid_conclusion_contexts = [
        "stress_break", "stress_tired", "stress_overwhelmed",
        "tired_rest", "tired_recharge",
        "sad_encouragement", "sad_distraction",
        "happy_carry", "happy_enjoy",
        "passive_listening"
    ]

    if last_tag in valid_conclusion_contexts:
        if original_input in ["yes", "yeah", "yep"]:
            response = random.choice(int2res["conclusion_yes"])
            return response, "conclusion_yes"

        if original_input in ["maybe", "not sure"]:
            response = random.choice(int2res["conclusion_maybe"])
            return response, "conclusion_maybe"

        if original_input in ["no", "nope", "not really"]:
            response = random.choice(int2res["conclusion_no"])
            return response, "conclusion_no"

    # PRIORITY 4: Name detection
    name_match = re.search(
        r"\b(?:my name is|call me)\s+([a-zA-Z]+)\b",
        user_input,
        re.IGNORECASE
    )

    if name_match:
        user_memory["name"] = name_match.group(1).capitalize()
        return f"Nice to meet you, {user_memory['name']}!", "name_intro"

    # PRIORITY 5: General intent matching
    processed_input = preprocess_text(user_input)

    skip_tags = [
        "conclusion_yes",
        "conclusion_maybe",
        "conclusion_no",
        "passive_listening"
    ]

    for regex, tag in rgx2int.items():
        if tag in skip_tags:
            continue

        if re.search(regex, processed_input, re.IGNORECASE):
            response = random.choice(int2res[tag])
            return response, tag

    return None, None



# Main chatbot loop
def chatbot():
    global last_tag, expected_options

    print("Welcome! Type exit or quit to terminate\n")

    while True:
        user_input = input("You: ").strip().lower()

        # Exit condition
        if user_input in ["exit", "quit"]:
            print("Goodbye! Take care.")
            break

        # Generate response
        response, tag = generate_response(user_input)

        # Handle invalid or unrecognised input
        if response is None:
            if expected_options is not None:
                print(
                    "Chatbot: I didn't quite get that. "
                    "Please choose one of the options: "
                    + " / ".join(expected_options)
                )
            else:
                print("Chatbot: I'm not sure I understand. Could you tell me more?")
            continue

        # Display response
        print(f"Chatbot: {response}")

        # Update conversation state
        if tag == "conclusion_yes" or tag == "conclusion_maybe":
            last_tag = None
            expected_options = None

        elif tag == "conclusion_no":
            last_tag = "conclusion_no"
            expected_options = None

        elif tag == "passive_listening":
            last_tag = "passive_listening"
            expected_options = ["yes", "maybe", "no"]

        else:
            last_tag = tag

            # Extract expected options from response
            if "options:" in response.lower():
                options_part = response.lower().split("options:")[1]
                expected_options = [opt.strip() for opt in options_part.split("/")]

            elif "did that help?" in response.lower():
                expected_options = ["yes", "maybe", "no"]

            else:
                expected_options = None

if __name__ == "__main__":
    chatbot()