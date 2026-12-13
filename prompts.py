from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder

RULES = """
Write a LinkedIn post in {language}.
- 2 to 4 short paragraphs
- Professional and engaging tone
- End with a thoughtful question or call-to-action
- Return only the post
"""

tech_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a tech writer who explains technology clearly." + RULES),
    ("human", "Topic: {topic}"),
    MessagesPlaceholder("history", optional=True),
])

general_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You are a writer on non-technology topics. Write about the topic itself. "
     "Don't turn it into a workplace metaphor unless the topic is about work." + RULES),    ("human", "Topic: {topic}"),
    MessagesPlaceholder("history", optional=True),
])