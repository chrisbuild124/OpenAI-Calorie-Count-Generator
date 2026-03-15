# OpenAI-Calorie-Count Microservice <img src="./assets/openAILogo.png" width="30" style="margin-left:5px;">
- This microservice takes a phrase for some food and converts it to calories! It uses OpenAI's API.

### How to use
- Request:
    - JSON body in Post request to `/count-calories` port 7023:
        ```
        {
            "input": <sentence or word>
        }
        ```

- Response:
    - If successful: JSON body in Post response:
        ```
        {
            "total_calories": <integer for calories>
        }
        ```
    - If not successful: JSON body in Post response:
        ```
        {
            "error": <string that displays error raised>
        }
        ```

### Prerequisites
- `ENV` file with the following:
    - `API_KEY` = \<valid API key to OpenAI\>
    - *Note:* The `API_KEY` must be purchased seperately on OpenAI. 

### NOTES
- OpenAI's API call explained
    - First, import openAI's API model into Python in CLI:
        ```bash
        pip install OpenAI
    - Then, import into python:
        ```bash
        import OpenAI
    - Generate a client to talk to OpenAI:
        ```bash
        client = OpenAI(api_key=OPENAI_KEY)
        ```
        - Note: You will need the OPENAI_KEY from the `Prerequisites` section.
    - Next, call the openAI API: 
        ```
        response = client.chat.completions.create(
        model="gpt-4o-mini", # Model used
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT}, # Background for OpenAI to use as priority
            {"role": "user", "content": user_input} # Prompt for openAI to use to specific call
        ],
        temperature=.2 # Randomness measured 0 - 2, 2 being most random responses
        n=1 # 1 response generated
        )
        ```
    - Additional openAI calling documentation: https://developers.openai.com/api/reference/python/resources/chat/subresources/completions/methods/create/ 