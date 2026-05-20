import PyPDF2

# Extract full text
def extract_text(file):
    text = ""
    try:
        pdf = PyPDF2.PdfReader(file)
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    except Exception as e:
        print("Error:", e)

    return text.lower()


# Extract ONLY skills section
def extract_skills_section(text):

    keywords = [
        "skills",
        "technical skills",
        "programming skills"
    ]

    stop_keywords = [
        "education",
        "experience",
        "projects",
        "summary"
    ]

    lines = text.split("\n")

    capture = False
    skills_text = ""

    for line in lines:
        l = line.strip().lower()

        # Start capturing
        if any(k in l for k in keywords):
            capture = True
            continue

        # Stop when next section starts
        if capture and any(k in l for k in stop_keywords):
            break

        if capture:
            skills_text += " " + l

    return skills_text.strip()