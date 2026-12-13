# # import os
# # from dotenv import load_dotenv
# # from langchain_google_genai import ChatGoogleGenerativeAI

# # load_dotenv()

# # llm = ChatGoogleGenerativeAI(model=os.getenv("GEMINI_MODEL"))

# # response = llm.invoke("Say hello in Bengali.")
# # print(response.text)

# # from prompts import tech_prompt

# # filled = tech_prompt.invoke({"topic": "AI in Healthcare", "language": "English"})

# # for message in filled.messages:
# #     print(message.type.upper(), ":", message.content)

# from router import router_chain

# for topic in ["AI in Healthcare", "Remote Work Productivity", "কর্মক্ষেত্রে মানসিক স্বাস্থ্য"]:
#     result = router_chain.invoke({"topic": topic})
#     print(topic, "->", result.category)

from writers import tech_chain, general_chain

print(tech_chain.invoke({"topic": "AI in Healthcare", "language": "English"}))
print("-" * 40)
print(general_chain.invoke({"topic": "Remote Work Productivity", "language": "Bengali"}))