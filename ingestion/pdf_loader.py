import os

def load_pdfs(pdf_dir: str):

    files = os.listdir(pdf_dir)

    pdf_paths = []
    for file_name in files:
        if file_name.lower().endswith(".pdf"):
            full_path = os.path.join(pdf_dir, file_name)
            pdf_paths.append(full_path)

    return pdf_paths