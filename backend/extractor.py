import re
from collections import Counter
from pypdf import PdfReader


def extract_data(pdf_path: str, filename: str) -> dict:
    reader = PdfReader(pdf_path)
    pages = len(reader.pages)

    full_text = ""
    for page in reader.pages:
        full_text += page.extract_text() + "\n"

    return {
        "filename": filename,
        "pages": pages,
        "word_count": len(full_text.split()),
        "summary": extract_summary(full_text),
        "names": extract_names(full_text),
        "dates": extract_dates(full_text),
        "numbers": extract_numbers(full_text),
        "emails": extract_emails(full_text),
        "key_phrases": extract_key_phrases(full_text),
    }


def extract_summary(text: str) -> str:
    """Return the first 3 meaningful sentences as a summary."""
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    meaningful = [s.strip() for s in sentences if len(s.strip()) > 40][:3]
    return " ".join(meaningful) if meaningful else "No summary available."


def extract_names(text: str) -> list:
    """Extract capitalized proper name patterns (Title Case sequences)."""
    pattern = r'\b([A-Z][a-z]+(?:\s[A-Z][a-z]+){1,3})\b'
    matches = re.findall(pattern, text)

    # Filter out common false positives
    stopwords = {"The", "This", "That", "These", "Those", "With", "From",
                 "Dear", "Dear", "Please", "Thank", "Note", "Section", "Figure"}
    names = [m for m in matches if m.split()[0] not in stopwords]

    # Deduplicate and return top 10
    counts = Counter(names)
    return [name for name, _ in counts.most_common(10)]


def extract_dates(text: str) -> list:
    """Extract various date formats."""
    patterns = [
        r'\b\d{1,2}[\/\-]\d{1,2}[\/\-]\d{2,4}\b',           # 12/31/2023 or 31-12-2023
        r'\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+\d{1,2},?\s+\d{4}\b',  # Jan 5, 2024
        r'\b\d{1,2}\s+(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+\d{4}\b',    # 5 January 2024
        r'\b(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{4}\b',  # January 2024
        r'\b\d{4}\b',  # standalone years like 2023
    ]
    found = []
    for pattern in patterns:
        found.extend(re.findall(pattern, text, re.IGNORECASE))

    # Deduplicate years only if few other dates found
    seen = set()
    unique = []
    for d in found:
        if d not in seen:
            seen.add(d)
            unique.append(d)
    return unique[:12]


def extract_numbers(text: str) -> list:
    """Extract currency amounts, percentages, and notable numbers."""
    patterns = [
        r'[\$\£\€\₹]\s?\d+[\d,]*(?:\.\d+)?(?:\s?(?:million|billion|thousand|crore|lakh))?',  # currency
        r'\b\d+[\d,]*(?:\.\d+)?\s?%',           # percentages
        r'\b\d+[\d,]*(?:\.\d+)?\s?(?:million|billion|thousand|crore|lakh)\b',  # large numbers
    ]
    found = []
    for pattern in patterns:
        found.extend(re.findall(pattern, text, re.IGNORECASE))

    seen = set()
    unique = []
    for n in found:
        n = n.strip()
        if n not in seen:
            seen.add(n)
            unique.append(n)
    return unique[:12]


def extract_emails(text: str) -> list:
    """Extract email addresses."""
    pattern = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'
    return list(set(re.findall(pattern, text)))[:6]


def extract_key_phrases(text: str) -> list:
    """Extract frequently repeated meaningful phrases (2-3 word combos)."""
    words = re.findall(r'\b[a-zA-Z]{4,}\b', text.lower())
    stopwords = {"with", "this", "that", "from", "have", "been", "will", "which",
                 "they", "their", "there", "were", "also", "more", "than", "into",
                 "each", "such", "some", "when", "then", "both", "about", "other"}
    filtered = [w for w in words if w not in stopwords]

    bigrams = [f"{filtered[i]} {filtered[i+1]}" for i in range(len(filtered) - 1)]
    counts = Counter(bigrams)
    top = [phrase for phrase, count in counts.most_common(20) if count > 1]
    return top[:8]
