# LangChain Demo

## arXiv retriever

Install the project dependencies:

```powershell
uv sync
```

Retrieve paper abstracts:

```python
from langchain_arxiv import ArxivRetriever

retriever = ArxivRetriever(k=3)
docs = retriever.invoke('ti:"attention is all you need"')

for doc in docs:
    print(doc.metadata["title"])
    print(doc.metadata["source_format"])
```

Or fetch a paper by arXiv ID:

```python
docs = retriever.invoke("1706.03762")
```

For full paper text, set `full_text=True`:

```python
retriever = ArxivRetriever(full_text=True, k=2)
docs = retriever.invoke("2404.19756")
```