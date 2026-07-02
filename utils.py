import json
import os
import docx


def read_docx(file_path):
    """
    Reads text from a DOCX job description file.
    """

    if not os.path.exists(file_path):
        raise FileNotFoundError(
            f"Job Description file not found: {file_path}"
        )

    document = docx.Document(file_path)

    paragraphs = []

    for para in document.paragraphs:

        text = para.text.strip()

        if text:
            paragraphs.append(text)

    return " ".join(paragraphs)


def load_jsonl(file_path):
    """
    Loads JSONL dataset.
    Skips invalid lines safely.
    """

    if not os.path.exists(file_path):
        raise FileNotFoundError(
            f"Candidate dataset not found: {file_path}"
        )

    data = []

    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as file:

        for line in file:

            line = line.strip()

            if not line:
                continue

            try:

                data.append(
                    json.loads(line)
                )

            except json.JSONDecodeError:

                continue

    return data