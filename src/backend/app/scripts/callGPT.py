from openai import OpenAI
from openai import AssistantEventHandler

API_KEY = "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"
client = OpenAI(api_key=API_KEY)
assistant_filter = "asst_EvbCiFqbyzQ7zfEQWeJ4Xe19"
assistant_analysis = "asst_qXJcVgIl79CbvuGTPRn40vBO"

def createThread():
    return client.beta.threads.create().id

def chat(assistant, thread, user_message):
    if (assistant == "filter"): assistant = assistant_filter
    elif (assistant == "analysis"): assistant = assistant_analysis

    print("Assistant:", assistant, "\nThread:", thread, "\nMessage:", user_message)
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