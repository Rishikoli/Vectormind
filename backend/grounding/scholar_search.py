import arxiv
from typing import List
from models.pipeline import Citation

def search_arxiv(query: str, max_results: int = 3) -> List[Citation]:
    """
    Searches ArXiv for relevant scientific papers.
    """
    try:
        search = arxiv.Search(
            query=query,
            max_results=max_results,
            sort_by=arxiv.SortCriterion.Relevance
        )
        
        citations = []
        for result in search.results():
            citations.append(Citation(
                title=result.title,
                source_url=result.entry_id,
                relevance="ArXiv Grounding",
                snippet=result.summary[:200] + "..."
            ))
        return citations
    except Exception as e:
        print(f"ArXiv Search Error: {e}")
        return []
