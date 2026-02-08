def parse_sections(markdown_text: str):
    """
    Parse markdown text into structured sections based on headers.
    """
    sections = []

    current_section_title = "Document Start"
    current_section_content = []

    lines = markdown_text.split("\n")

    for line in lines:
        stripped_line = line.strip()

        # Check if line is a markdown header
        if stripped_line.startswith("#"):
            # Save previous section before starting new one
            if current_section_content:
                sections.append({
                    "section": current_section_title,
                    "content": "\n".join(current_section_content).strip()
                })

            # Clean header text to get section name
            section_title = stripped_line.lstrip("#").replace("*", "").strip()

            current_section_title = section_title
            current_section_content = []

        else:
            current_section_content.append(line)

    # Save the last section
    if current_section_content:
        sections.append({
            "section": current_section_title,
            "content": "\n".join(current_section_content).strip()
        })

    return sections
