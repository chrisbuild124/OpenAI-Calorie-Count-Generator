from flask import Flask, request, jsonify
from dotenv import load_dotenv
from openai import OpenAI
import os

# -----------------------------
# A backend microservice to check the calorie count of
# a given string expression.
# -----------------------------
PORT = 7023
DEBUG_MODE = True
MAX_RETRIES = 3
TIMEOUT = 1

app = Flask(__name__)
load_dotenv()
OPENAI_KEY = os.getenv("API_KEY")
client = OpenAI(api_key=OPENAI_KEY)

MAX_INPUT_LENGTH = 500
SYSTEM_PROMPT = """
You are a nutrition assistant.
Given a food description, estimate calories.
Return only a single integer representing the total calories. No other text.
Be concise and realistic.
Make sure to estimate based on the product amount.
"""

# -----------------------------
# Routes
# -----------------------------
@app.route('/')
def home():
    return 'OpenAI Microservice is running!'

@app.route('/count-calories', methods=['POST'])
def count_calories():
    """
    Retrieves the amount of calories from a given food description.
    Requires 'input' field in JSON body.
    """
    # Validate input
    data = request.get_json()
    validation_response, status_code = validate_input(data)
    if status_code != 200:
        return validation_response, status_code
    user_input = data['input']

    # Get calorie count
    try:
        total_calories = get_calorie_count(user_input)
        return jsonify({
            "total_calories": total_calories
            }), 200
    except ValueError as e:
        return jsonify({
            "error": str(e)
            }), 400
    except Exception as e:
        return jsonify({
            "error": str(e)
            }), 500

# -----------------------------
# Helpers
# -----------------------------
def validate_input(data):
    """
    Validates user's input for microservice.
    """
    if not data or 'input' not in data:
        return jsonify({"error": "Missing 'input' field in JSON body"}), 400
    
    user_input = data['input']

    if not isinstance(user_input, str) or not user_input.strip():
        return jsonify({
            "error": "Invalid input: 'input' must be a non-empty string"
            }), 400
    if len(user_input) > MAX_INPUT_LENGTH:
        return jsonify({
            "error": f"Input exceeds maximum length of {MAX_INPUT_LENGTH} characters"
            }), 400
    
    return None, 200

def get_calorie_count(user_input):
    """
    Retrieves calories from the user input using OpenAI API.
    Returns an integer or raises ValueError.
    """

    for _ in range(MAX_RETRIES):
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_input}
            ],
            temperature=.2,
            timeout=TIMEOUT,
            n=1
        )
        if response.choices:
            break

    # API response checks
    if not response.choices:
        raise ValueError("No response from OpenAI")

    choice = response.choices[0]

    try:
        content = choice.message.content
    except AttributeError:
        raise ValueError("Invalid response content from OpenAI")

    try:
        total_calories = int(content.strip())
    except ValueError:
        raise ValueError("Could not parse calorie count as integer")

    return total_calories

if __name__ == "__main__":
    app.run(port=PORT, debug=DEBUG_MODE)