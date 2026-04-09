from rename_articles import Paper
from pathlib import Path

# get a PDF to read
# filepath = "./data/unprocessed/1-s2.0-S073386272500015X.pdf"
# paper = Paper(filepath)
# print(paper.doi)
# print(paper.article_filename)
# paper.rename()

files = list(Path("./data/unprocessed").glob("*.pdf"))
for file in files:
    try:
        paper = Paper(file)
        paper.rename()
        # df = clean_ocr_text(raw_text, start_dates)
        # dfs.append(df)
    except Exception as e:
        print(f"Skipping {file.name}: {e}")
