import json                          # to save data as a file
from pathlib import Path             # to work with files and folders
import config
from ollama_client import embed


def split_into_chunks(text, size):   # cut a document into small pieces
    chunks, current = [], ""         # finished pieces, and the one being built
    for paragraph in text.split("\n\n"):     # blank lines separate paragraphs
        paragraph = paragraph.strip()        # remove extra spaces
        if current and len(current) + len(paragraph) > size:  # would be too big
            chunks.append(current)           # save the finished piece
            current = ""                     # start a new one
        while len(paragraph) > size:         # one huge paragraph
            chunks.append(paragraph[:size])  # take the first part
            paragraph = paragraph[size:]     # keep the rest
        current = (current + "\n\n" + paragraph).strip()  # add to current piece
    if current:                              # don't forget the last piece
        chunks.append(current)
    return chunks


def build_index():
    records = []                             # everything we will save
    for path in Path(config.DOCS_FOLDER).glob("*"):   # every file in docs
        if path.suffix not in (".txt", ".md"):        # only text files
            continue
        text = path.read_text(encoding="utf-8")       # read the file
        for chunk in split_into_chunks(text, config.CHUNK_SIZE):
            records.append({"source": path.name, "text": chunk})
    if not records:                          # nothing to index
        raise SystemExit("No .txt or .md text found in the docs folder.")
    # nomic-embed-text expects this prefix on documents
    vectors = embed(["search_document: " + r["text"] for r in records])
    for record, vector in zip(records, vectors):      # pair text with numbers
        record["vector"] = vector
    Path(config.INDEX_FILE).write_text(json.dumps(records), encoding="utf-8")
    print(f"Saved {len(records)} chunks to {config.INDEX_FILE}")


if __name__ == "__main__":           # run only when started directly
    build_index()
