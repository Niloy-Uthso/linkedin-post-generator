from langchain_core.runnables import RunnableBranch, RunnablePassthrough
from router import router_chain
from writers import tech_chain, general_chain

branch = RunnableBranch(
    (lambda x: x["category"] == "tech", tech_chain),
    general_chain,
)

pipeline = (
    RunnablePassthrough.assign(category=router_chain | (lambda r: r.category))
    .assign(post=branch)
)