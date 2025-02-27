import requests
from django.http import JsonResponse
from openai import OpenAI
from typing_extensions import override
from openai import AssistantEventHandler

API_KEY = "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"
client = OpenAI(api_key=API_KEY)

with open("./app/scripts/instruction.txt", "r") as f:
    instructions = f.read()

def createAssistant():
    assistant = client.beta.assistants.create(
        name="DatasetExplorer",
        instructions=instructions,
        tools=[{ "type": "code_interpreter" }],
        model="gpt-4o",
    )
    return assistant.id

def createThread():
    return client.beta.threads.create().id

def chat(assistant, thread, user_message):
    message = client.beta.threads.messages.create(
        thread_id=thread,
        role="user",
        content=user_message
    )

    run = client.beta.threads.runs.create_and_poll(
        thread_id=thread,
        assistant_id=assistant,
    )

    while run.status != 'completed':
        continue
    
    message = client.beta.threads.messages.list(thread_id=thread).data[0]
    print(message.content[0].text.value)
    
    return message.content[0].text.value