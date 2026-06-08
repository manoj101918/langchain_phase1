from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
load_dotenv()

# Ask for chatbot personality
personality = input("Enter chatbot personality: ")

# Prompt Template
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "{personality}"),
        ("human", "{question}")
    ]
)

# Groq LLM
llm = ChatGroq(
    model="llama-3.3-70b-versatile"
)

# Output Parser
parser = StrOutputParser()

# Chain
chain = prompt | llm | parser

print("\nChatbot Started!")
print("Type 'exit' to quit.\n")

while True:

    question = input("You: ")

    if question.lower() == "exit":
        print("Goodbye!")
        break

    print("Bot: ", end="", flush=True)

    # Stream response token by token
    for chunk in chain.stream(
        {
            "personality": personality,
            "question": question
        }
    ):
        print(chunk, end="", flush=True)

    print("\n")