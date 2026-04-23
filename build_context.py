from anthropic import Anthropic

messages = []

def add_user_messages(messages: list[dict[str, str]], text: str) -> list[dict[str, str]]:
    user_message = {
        "role": "user",
        "content": text
    }
    messages.append(user_message)

def add_assistant_messages(messages: list[dict[str, str]], text: str) -> list[dict[str, str]]:
    assistant_message = {
        "role": "assistant",
        "content": text
    }
    messages.append(assistant_message)

client = Anthropic(api_key = "")
def get_response() -> str:
    while True:
        text = input(">")
        add_user_messages(messages, text)
        response = client.messages.create(
            model = "claude-haiku-4-5",
            max_tokens= 200,
            messages= messages
        )
        answer = response.content[0].text
        print(answer)
        add_assistant_messages(messages, answer)

if __name__ == "__main__":
    get_response()