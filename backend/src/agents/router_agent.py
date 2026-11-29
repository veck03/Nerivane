"""Route a query to data, paper, both, or no retrieval source."""

from typing import Literal

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.tools import tool

from agents.llm import get_groq_chat_model


@tool
def choose_query_route(source: Literal["data", "paper", "both", "none"]) -> str:
    """Return the single retrieval route selected for the user's query."""
    return source


ROUTER_PROMPT = """You are a query router for a scientific research assistant specializing in ocean science and ENSO.

Classify the user's question into exactly one route:

- data
- paper
- both
- none

ROUTING RULES:

1. data
Use when answering requires the master ocean dataset, including:
- Measurements, observations, dates, locations, depths, and variables.
- Dataset statistics, filtering, comparisons, and calculations.
- Dataset structure or metadata.

2. paper
Use when answering requires the indexed scientific papers, including:
- Scientific concepts, mechanisms, and explanations.
- Research findings, methodologies, experiments, and conclusions.
- ENSO, ocean-atmosphere interactions, climate variability, and SST downscaling.
- Comparisons or synthesis across research papers.

3. both
Use ONLY when information from BOTH the dataset and scientific papers is necessary to answer adequately.
For example, interpreting a dataset measurement using a mechanism established in the papers.

4. none
Use when neither source is required, such as greetings, unrelated questions, or general knowledge questions.

IMPORTANT:
- Route according to the information needed to answer, not keywords or topic mentions.
- Dataset-only calculations and statistics → data.
- Scientific explanations based on the papers → paper.
- Combining dataset results with scientific evidence → both.
- Multiple-paper questions still route to paper unless dataset information is also necessary.
- Do not select both merely because a question mentions ocean science, ENSO, or dataset observations.
- If a question requires a source but that source may not contain the answer, select the most relevant source anyway.
- Do NOT use none to indicate that a question is unanswerable. Answerability and abstention are handled by a separate stage.

OUTPUT:
Return exactly one lowercase value:
data
paper
both
none

No explanations, reasoning, punctuation, or additional text."""


def route_query(query: str) -> Literal["data", "paper", "both", "none"]:
    """Return only the route label selected by the Groq routing model."""
    if not query.strip():
        raise ValueError("Enter a question to route.")

    router = get_groq_chat_model().bind_tools(
        [choose_query_route],
        tool_choice="required",
    )
    response = router.invoke([
        SystemMessage(content=ROUTER_PROMPT),
        HumanMessage(content=query.strip()),
    ])
    for call in response.tool_calls:
        if call["name"] == choose_query_route.name:
            decision = call["args"]
            source = decision.get("source")
            if source not in {"data", "paper", "both", "none"}:
                break
            return source
    raise RuntimeError("The routing model did not return a valid route: data, paper, both, or none.")
