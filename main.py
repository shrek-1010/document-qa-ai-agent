from dotenv import load_dotenv
from ingestion.pdf_loader import load_pdfs
from ingestion.text_extractor import extract_markdown
from ingestion.section_parser import parse_sections
from processing.chunker import chunk_text
from agent.query_router import route_query
from retrieval.semantic_retriever import retrieve_relevant_chunks
from agent.responder import generate_answer
from tools.arxiv_tool import search_arxiv, format_for_llm

# Load environment variables
load_dotenv()


def query_documents(user_query, pdfs):
    """Query your local PDF documents."""
    print(f"\n{'='*60}")
    print(f"SEARCHING IN {len(pdfs)} DOCUMENT(S)...")
    # print(f"{'='*60}")
    
    all_context_chunks = []
    
    for pdf_path in pdfs:
        # Extract and parse PDF
        markdown = extract_markdown(pdf_path)
        sections = parse_sections(markdown)
        
        # Route query to relevant sections
        routed_sections = route_query(user_query, sections)
        
        # 🔍 DEBUG: Show routing results
        pdf_name = pdf_path.split('/')[-1]
        print(f"  📄 {pdf_name}: {len(routed_sections)} sections routed from {len(sections)} total")
        
        # Chunk the content
        for section in routed_sections:
            chunks = chunk_text(section["content"])
            all_context_chunks.extend(chunks)
            print(f"    ├─ {section['section']}: {len(chunks)} chunks")
    
    # 🔍 DEBUG: Show total chunks before retrieval
    print(f"\n  🔍 Total chunks collected: {len(all_context_chunks)}")
    print(f"  🎯 Retrieving top {9} most relevant chunks...")
    
    # Retrieve top relevant chunks across ALL documents
    top_chunks = retrieve_relevant_chunks(
        query=user_query,
        chunks=all_context_chunks,
        top_k=3
    )
    
    if not top_chunks:
        return "No relevant information found in the documents."
    
    # Generate answer
    answer = generate_answer(top_chunks, user_query)
    return answer


def search_arxiv_papers(query):
    """Search Arxiv for research papers."""
    print(f"\n{'='*60}")
    print("SEARCHING ARXIV...")
    print(f"{'='*60}")
    
    papers = search_arxiv(query, max_results=3)
    
    if not papers:
        return "No papers found on Arxiv."
    
    return format_for_llm(papers)


def main():
    """Main interactive loop."""
    # Load PDFs once at startup
    # print("\n" + "="*60)
    print("   DOCUMENT Q&A AI AGENT")
    print("   Powered by Gemini 2.5 Flash")
    print("="*60)
    
    pdfs = load_pdfs("data/pdfs")
    print(f"✅ Loaded {len(pdfs)} PDF document(s)")
    
    while True:
        print("\n" + "-"*60)
        print("MAIN MENU:")
        print("1. Query my documents")
        print("2. Search Arxiv papers")
        print("3. Exit")
        print("-"*60)
        
        choice = input("Enter choice (1/2/3): ").strip()
        
        if choice == "1":
            # Query local documents
            user_query = input("\n📄 Enter your question: ").strip()
            
            if not user_query:
                print("❌ Please enter a valid question.")
                continue
            
            print(f"\n🔍 Query: {user_query}")
            answer = query_documents(user_query, pdfs)
            
            print(f"\n{'='*60}")
            print("ANSWER:")
            print(f"{'='*60}")
            print(answer)
            print(f"{'='*60}\n")
        
        elif choice == "2":
            # Search Arxiv
            query = input("\n📚 Enter search terms (e.g., 'BERT transformers'): ").strip()
            
            if not query:
                print("❌ Please enter valid search terms.")
                continue
            
            print(f"\n🔍 Searching for: {query}")
            results = search_arxiv_papers(query)
            
            print(f"\n{'='*60}")
            print("ARXIV RESULTS:")
            print(f"{'='*60}")
            print(results)
            print(f"{'='*60}\n")
        
        elif choice == "3":
            # Exit
            print("\n Thank you for using Document Q&A AI Agent!")
            print("="*60)
            break
        
        else:
            print(" Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
