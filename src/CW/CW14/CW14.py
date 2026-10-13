from openai import OpenAI

# This client can be used for other model providers
# as well, like google, anthropic, etc..

from openai import OpenAI

client = OpenAI(base_url="https://api.gapgpt.app/v1", api_key="sk-31jT1g8RkkhZaTuzFaA6fwqjINYaBWEg7ZPAFI7OtiXfbjCI")

response = client.chat.completions.create(
    model="gapgpt-gemma-26b-a4b",
    messages=[{"role": "user", "content": "سلام!"}]
)
print(response.choices[0].message.content)