# AI LinkedIn Post Generator
**Live demo:** https://linkedin-post-generator-fxnfsfgrzuwek2ewe7qhqw.streamlit.app/

An AI agent built with LangChain and Google Gemini that writes LinkedIn posts from a topic and a language. A router decides whether the topic is about technology and hands it to the matching writer.
 
## Features
 
- Automatic routing between a Tech Writer and a General Writer
- Posts in English, Bengali or Spanish
- Follow-up edits such as "make it shorter" or "add an example"
- Streamlit web app and a terminal version
 
## Agent workflow
 
```
Topic + Language
       |
     Router  (classifies the topic: tech or general)
       |
  RunnableBranch
   /          \
Tech Writer   General Writer
   \          /
  LinkedIn post  <-->  follow-up edits (memory)
```
 
## Routing logic
 
1. The router chain sends the topic to Gemini with a classification prompt.
2. Structured output (a Pydantic model) limits the answer to `tech` or `general`.
3. A topic is `tech` when its **main subject** is technology, such as software, AI or hardware. Everything else is `general`.
4. `RunnableBranch` runs the Tech Writer for `tech`, and the General Writer otherwise.
 
Follow-up edits go straight to the writer chosen for the first draft, so the topic is not classified again.
 
## Post rules
 
Both writers are instructed to produce:
 
- 2 to 4 short paragraphs
- A professional, engaging tone
- A closing question or call-to-action
- Text in the selected language
 
These rules are set in the prompt. The code does not validate the output.
 
## Concepts used
 
| Concept | Where |
|---|---|
| Prompt templates | `prompts.py`, `router.py` |
| Chains (`prompt \| model \| parser`) | `writers.py` |
| Conditional routing | `pipeline.py` |
| Memory (message history) | `app.py`, `main.py` |
 
## Project structure
 
| File | Purpose |
|---|---|
| `app.py` | Streamlit web app |
| `main.py` | Terminal version |
| `llm.py` | Gemini model setup |
| `prompts.py` | Writer prompt templates |
| `router.py` | Topic classification |
| `writers.py` | Tech and General writer chains |
| `pipeline.py` | Connects the router to the writers |
 
## Setup
 
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```
 
Create a `.env` file:
 
```
GOOGLE_API_KEY=your_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
```
 
## Run
 
```bash
streamlit run app.py   # web app
python main.py         # terminal
```
 
## Examples
 
| Topic | Language | Writer |
|---|---|---|
| AI in Healthcare | English | Tech Writer |
| Remote Work Productivity | Bengali | General Writer |
 
## Limitations
 
- No web search, so facts and recent events should be checked before posting.
- Memory lasts only for the current session.
 