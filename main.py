from pipeline import pipeline
from langchain_core.messages import AIMessage, HumanMessage
from writers import tech_chain, general_chain
topic = input("Topic: ")
language = input("Language: ")

result = pipeline.invoke({"topic": topic, "language": language})

writer = "Tech Writer" if result["category"] == "tech" else "General Writer"
print(f"\nCategory: {result['category']} -> {writer}\n")
print(result["post"])

chain = tech_chain if result["category"] == "tech" else general_chain
post = result["post"]
history = []

while True:
    change = input("\nWhat should I change? (Enter to quit): ")
    if not change:
        break
    history += [AIMessage(post), HumanMessage(change)]
    post = chain.invoke({"topic": topic, "language": language, "history": history})
    print("\n" + post)