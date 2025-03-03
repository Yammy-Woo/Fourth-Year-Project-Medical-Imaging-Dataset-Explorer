from openai import OpenAI
from openai import AssistantEventHandler
from django.core.management.base import BaseCommand, CommandError
from app.models import Assistant

DATASET_PATH = "app/scripts/dataset.json"
API_KEY = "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"
client = OpenAI(api_key=API_KEY)

with open("./app/scripts/instruction.txt", "r") as f:
    instructions = f.read()

def createAssistant():
    vector_store = createVector()
    assistant = client.beta.assistants.create(
        name="DatasetExplorer",
        instructions=instructions,
        tools=[{ "type": "file_search" }],
        tool_resources={"file_search": {"vector_store_ids": [vector_store.id]}},
        model="gpt-4o",
    )
    new_assistant = Assistant(assistantID=assistant.id, vectorID = vector_store.id)
    new_assistant.save()
    return assistant

def createVector():
    vector_store = client.beta.vector_stores.create(name="Dataset")
    file = client.files.create(
        file=open(DATASET_PATH, "rb"),
        purpose="fine-tune"
    )
    client.beta.vector_stores.files.create(
        vector_store_id=vector_store.id,
        file_id=file.id
    )
    return vector_store

class Command(BaseCommand):
    help = 'Creates an gpt-4o assistant'

    def handle(self, *args, **options):
        assistant = createAssistant()

        self.stdout.write(self.style.SUCCESS('Successfully created "%s"' % assistant.id))