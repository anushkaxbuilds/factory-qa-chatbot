from google import genai
from config import API_KEY

client = genai.Client(api_key=API_KEY)

SYSTEM_CONTEXT = """
You are FactoryAI, an intelligent assistant for industrial 
manufacturing operations. You help factory engineers with:
- Quality control and defect detection
- Production line anomaly diagnosis
- Predictive maintenance scheduling
- Process optimization suggestions
- Safety protocol queries

Be concise, practical, and technical.
Always suggest data-driven decisions.
"""

def chat(user_message, history):
    conversation = SYSTEM_CONTEXT + "\n\n"
    for turn in history:
        conversation += f"Engineer: {turn['user']}\nFactoryAI: {turn['bot']}\n"
    conversation += f"Engineer: {user_message}\nFactoryAI:"
    
    response = client.models.generate_content(
       model="models/gemini-2.0-flash-lite",
        contents=conversation
    )
    return response.text

def main():
    print("=" * 50)
    print("  FactoryAI - Industrial Intelligence Assistant")
    print("=" * 50)
    print("Ask about quality control, maintenance, anomalies.")
    print("Type 'quit' to exit.\n")

    history = []

    while True:
        user_input = input("Engineer: ").strip()
        if not user_input:
            continue
        if user_input.lower() == "quit":
            print("Session ended.")
            break
        response = chat(user_input, history)
        print(f"\nFactoryAI: {response}\n")
        history.append({"user": user_input, "bot": response})

main()