import OpenAI from "openai";
const openai = new OpenAI();

async function createAssistant() {
    const assistant = await openai.beta.assistants.create({
      name: "Math Tutor",
      instructions: "You are a personal math tutor. Write and run code to answer math questions.",
      tools: [{ type: "code_interpreter" }],
      model: "gpt-4o"
    });
  }

console.log(completion.choices[0].message);

const thread = await openai.beta.threads.create();