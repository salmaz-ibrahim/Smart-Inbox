import json
import ollama


def interpret_user_request(user_input):

    prompt = f"""
    Return ONLY valid JSON with the following format:

    {{
        "action": "remove",
        "sender": "LinkedIn"
    }}

    User input:
    {user_input}
    """

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        format="json"
    )
    print(f"response is: {response}")
    print(type(response))
#return response

    content = (
        response.message.content
        )
    print(content)

    try:
        return json.loads(content)
    except json.JSONDecodeError:
        print("Failed to parse JSON from model response.")
        print(f"Invalid json content: {content}")