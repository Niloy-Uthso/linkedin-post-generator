from typing import Literal
from pydantic import BaseModel
from langchain_core.prompts import ChatPromptTemplate
from llm import llm

class TopicClass(BaseModel):
    category: Literal["tech", "general"]

router_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "Classify the topic. 'tech' means its main subject is technology, "
     "such as software, AI or hardware. Everything else is 'general'."),
    ("human", "{topic}"),
])

router_chain = router_prompt | llm.with_structured_output(TopicClass)