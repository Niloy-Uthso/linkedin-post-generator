from langchain_core.output_parsers import StrOutputParser
from llm import llm
from prompts import tech_prompt, general_prompt

parser = StrOutputParser()

tech_chain = tech_prompt | llm | parser
general_chain = general_prompt | llm | parser