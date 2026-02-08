# tools/arxiv_tool.py

import arxiv
import os


def search_arxiv(query: str, max_results: int = 3):
    """
    Search Arxiv for research papers,pAPER INFO
    
    """
    try:
        # Search Arxiv API
        search = arxiv.Search(
            query=query,
            max_results=max_results,
            sort_by=arxiv.SortCriterion.Relevance
        )
        
        # Extract paper information
        results = []
        for paper in search.results():
            results.append({
                "title": paper.title,
                "authors": ", ".join([a.name for a in paper.authors]),
                "summary": paper.summary.replace("\n", " "),
                "pdf_url": paper.pdf_url,
                "arxiv_id": paper.entry_id.split("/")[-1]
            })
        
        return results
    
    except Exception as e:
        print(f"❌ Arxiv search error: {e}")
        return []


def download_paper(arxiv_id: str, save_dir: str = "data/pdfs"):
    """
    download paper from arxiv id ,save into directory of our pdfs which is data/pdfs
    """
    try:
        # Create directory if needed
        os.makedirs(save_dir, exist_ok=True)
        
        # Fetch and download paper
        search = arxiv.Search(id_list=[arxiv_id])
        paper = next(search.results())
        pdf_path = paper.download_pdf(dirpath=save_dir)
        
        print(f"✅ Downloaded: {paper.title[:50]}...")
        return pdf_path
    
    except Exception as e:
        print(f"❌ Download failed for {arxiv_id}: {e}")
        return None


def format_for_llm(papers: list) -> str:
    """
    Format search results for LLM to understand.
    
    Args:
        papers: List of paper dictionaries from search_arxiv()
    
    Returns:
        Formatted string ready for LLM context
    """
    if not papers:
        return "No papers found on Arxiv."
    
    output = f"Found {len(papers)} papers:\n\n"
    
    for i, paper in enumerate(papers, 1):
        output += f"{i}. {paper['title']}\n"
        output += f"   Authors: {paper['authors']}\n"
        output += f"   Summary: {paper['summary'][:250]}...\n"
        output += f"   PDF: {paper['pdf_url']}\n\n"
    
    return output


# Test the functions
if __name__ == "__main__":
    print("Testing Arxiv tool...\n")
    
    # Search for papers
    papers = search_arxiv("baaaaa baaaaa black sheepppp", max_results=2)
    
    if papers:
        print(format_for_llm(papers))
    else:
        print("Search failed")
