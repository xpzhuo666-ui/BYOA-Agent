"""
Tool implementations for the BYOA command-line agent.

Each function is designed to be called by OpenAI function/tool calling.
They can also be imported and tested directly without running the agent.
"""

import csv
from pathlib import Path
from statistics import mean
from typing import Dict, List, Optional

import requests
from pypdf import PdfReader


PROJECT_ROOT = Path(__file__).resolve().parent
TEST_DATA_DIR = PROJECT_ROOT / "test_data"
REQUEST_HEADERS = {
    "User-Agent": "BYOA-University-Agent/1.0 (educational project)"
}


def resolve_local_file(file_path: str, expected_suffix: str) -> Path:
    """
    Resolve a user-provided file path.

    If the user only provides a filename, this function checks the current
    project folder first, then the test_data folder.
    """
    path = Path(file_path).expanduser()

    candidates = []
    if path.is_absolute():
        candidates.append(path)
    else:
        candidates.append(PROJECT_ROOT / path)
        candidates.append(TEST_DATA_DIR / path.name)

    for candidate in candidates:
        if candidate.exists() and candidate.is_file():
            if candidate.suffix.lower() == expected_suffix.lower():
                return candidate
            raise ValueError(f"Expected a {expected_suffix} file, but got: {candidate}")

    searched_locations = ", ".join(str(candidate) for candidate in candidates)
    raise FileNotFoundError(f"File not found. Checked: {searched_locations}")


def read_pdf(pdf_path: str) -> str:
    """
    Read a local PDF file and extract text from every page.

    Args:
        pdf_path: Full path or filename of the PDF file.

    Returns:
        Extracted text from the PDF.
    """
    resolved_path = resolve_local_file(pdf_path, ".pdf")

    reader = PdfReader(str(resolved_path))
    page_text: List[str] = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        page_text.append(f"--- Page {page_number} ---\n{text.strip()}")

    combined_text = "\n\n".join(page_text).strip()

    if not combined_text:
        return f"No readable text was found in {resolved_path}."

    return f"PDF path: {resolved_path}\n\n{combined_text}"


def search_web(query: str) -> str:
    """
    Search the web using free public APIs.

    The primary source is DuckDuckGo's Instant Answer API. If that API is
    unavailable on the user's network, the tool falls back to Wikipedia's
    OpenSearch API. Neither API requires a separate API key.
    """
    if not query.strip():
        return "Error: Search query cannot be empty."

    url = "https://api.duckduckgo.com/"
    params = {
        "q": query,
        "format": "json",
        "no_html": 1,
        "skip_disambig": 1,
    }

    duckduckgo_error = ""

    try:
        response = requests.get(url, params=params, headers=REQUEST_HEADERS, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException as error:
        duckduckgo_error = str(error)
        data = {}
    except ValueError:
        duckduckgo_error = "The DuckDuckGo API response was not valid JSON."
        data = {}

    results: List[str] = []

    abstract = data.get("AbstractText")
    abstract_url = data.get("AbstractURL")
    if abstract:
        source = f" Source: {abstract_url}" if abstract_url else ""
        results.append(f"1. {abstract}{source}")

    related_topics = data.get("RelatedTopics", [])
    for topic in related_topics:
        if "Topics" in topic:
            nested_topics = topic.get("Topics", [])
        else:
            nested_topics = [topic]

        for nested_topic in nested_topics:
            text = nested_topic.get("Text")
            first_url = nested_topic.get("FirstURL")
            if text:
                number = len(results) + 1
                source = f" Source: {first_url}" if first_url else ""
                results.append(f"{number}. {text}{source}")
            if len(results) >= 5:
                break

        if len(results) >= 5:
            break

    if results:
        return f"Search results for '{query}':\n" + "\n".join(results)

    wikipedia_results = _search_wikipedia(query)
    if wikipedia_results:
        note = ""
        if duckduckgo_error:
            note = f"\nNote: DuckDuckGo was unavailable, so Wikipedia fallback was used."
        return f"Search results for '{query}':\n" + "\n".join(wikipedia_results) + note

    if not results:
        heading = data.get("Heading")
        answer = data.get("Answer")
        if heading or answer:
            return f"Search result for '{query}': {heading} {answer}".strip()
        if duckduckgo_error:
            return (
                f"Search error: DuckDuckGo failed ({duckduckgo_error}) and "
                "Wikipedia fallback returned no concise results."
            )
        return f"No concise results found for '{query}'. Try a more specific query."


def _search_wikipedia(query: str) -> List[str]:
    """Fallback web search using Wikipedia's free OpenSearch API."""
    url = "https://en.wikipedia.org/w/api.php"
    params = {
        "action": "opensearch",
        "search": query,
        "limit": 5,
        "namespace": 0,
        "format": "json",
    }

    try:
        response = requests.get(url, params=params, headers=REQUEST_HEADERS, timeout=10)
        response.raise_for_status()
        data = response.json()
    except (requests.RequestException, ValueError):
        return []

    if len(data) < 4:
        return []

    titles = data[1]
    descriptions = data[2]
    urls = data[3]

    results: List[str] = []
    for index, title in enumerate(titles[:5], start=1):
        description = descriptions[index - 1] if index - 1 < len(descriptions) else ""
        page_url = urls[index - 1] if index - 1 < len(urls) else ""
        summary = f"{index}. {title}"
        if description:
            summary += f" - {description}"
        if page_url:
            summary += f" Source: {page_url}"
        results.append(summary)

    return results


def _try_float(value: str) -> Optional[float]:
    """Convert a CSV value to float when possible."""
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _numeric_column_stats(rows: List[Dict[str, str]], fieldnames: List[str]) -> List[str]:
    """Create average, minimum, and maximum summaries for numeric CSV columns."""
    summaries: List[str] = []

    for fieldname in fieldnames:
        numeric_values = [
            number
            for row in rows
            if (number := _try_float(row.get(fieldname, ""))) is not None
        ]

        if not numeric_values:
            continue

        summaries.append(
            (
                f"{fieldname}: "
                f"average={mean(numeric_values):.2f}, "
                f"minimum={min(numeric_values):.2f}, "
                f"maximum={max(numeric_values):.2f}, "
                f"count={len(numeric_values)}"
            )
        )

    return summaries


def read_csv(csv_path: str) -> str:
    """
    Read a CSV file and return its contents plus simple numeric statistics.

    Args:
        csv_path: Full path or filename of the CSV file.

    Returns:
        A readable table and statistics for numeric columns.
    """
    resolved_path = resolve_local_file(csv_path, ".csv")

    with resolved_path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        fieldnames = reader.fieldnames or []
        rows = list(reader)

    if not fieldnames:
        return f"CSV path: {resolved_path}\nThe CSV file has no header row."

    if not rows:
        return f"CSV path: {resolved_path}\nThe CSV file has headers but no data rows."

    table_lines = [", ".join(fieldnames)]
    for row in rows:
        table_lines.append(", ".join(row.get(fieldname, "") for fieldname in fieldnames))

    statistics = _numeric_column_stats(rows, fieldnames)
    statistics_text = "\n".join(statistics) if statistics else "No numeric columns found."

    return (
        f"CSV path: {resolved_path}\n\n"
        f"Rows: {len(rows)}\n"
        f"Columns: {', '.join(fieldnames)}\n\n"
        f"Contents:\n" + "\n".join(table_lines) + "\n\n"
        f"Numeric statistics:\n{statistics_text}"
    )
