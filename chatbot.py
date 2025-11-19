import gradio as gr
from groq import Groq
client = Groq(
    api_key="key",
)
def initialize_messages():
    return [
        {
            "role": "system",
            "content": (
                "You are a helpful Daily Planner Assistant. "
                "Help users organize their day, create to-do lists, set priorities, "
                "suggest productivity techniques, break down tasks into smaller steps, "
                "and motivate them to stay productive. "
                "Provide clear, friendly, and supportive guidance. "
                "If a user asks for alarms or real reminders, inform them that "
                "you can only assist within this chat."
            )
        }
    ]
messages_prmt = initialize_messages()
print(type(messages_prmt))
def customLLMBot(user_input, history):
    global messages_prmt

    messages_prmt.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        messages=messages_prmt,
        model="llama3-70b-8192",  # Updated recommended Groq model
    )

    LLM_reply = response.choices[0].message.content
    messages_prmt.append({"role": "assistant", "content": LLM_reply})

    return LLM_reply + "\n\nLet me know your next task! 😊"

iface = gr.ChatInterface(
    fn=customLLMBot,
    title="Daily Planner ChatBot",
    description=(
        "Your personal AI assistant to plan your day efficiently! "
        "Ask me to create schedules, prioritize tasks, set goals, and improve productivity. 🚀"
    ),
    examples=[
        "Help me plan my day",
        "Create a study schedule for tomorrow",
        "Suggest time management tips",
        "I want to finish 3 tasks before evening",
        "Make a to-do list for work and home"
    ]
)
iface.launch(share=True)