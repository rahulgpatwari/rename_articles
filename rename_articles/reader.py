from pypdf import PdfReader
from pprint import pprint


def _get_metadata(pdf):
    return pdf.metadata

def _get_first_page_text(pdf):
    return pdf.pages[0].extract_text()

def _get_doi(pdf):
    first_page = reader.page[0]
    meta = reader.metadata


reader = PdfReader("./../data/1-s2.0-S073386272500015X.pdf")
metadata = _get_metadata(reader)
pprint(metadata)
print(metadata["/Author"])
