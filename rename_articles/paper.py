from pypdf import PdfReader
from pprint import pprint
import re
import requests
import shutil
from pathlib import Path

class Paper:

    def __init__(self, filepath):
        self.reader = PdfReader(filepath)
        self.filepath = filepath
        self.doi = self._get_doi()
        self.metadata = self._get_metadata()
        self._get_crossref_json_file()


    def _get_doi(self): 
        try: 
            meta = self._get_metadata()
            doi = meta["/doi"]
            if not doi:
                doi = self._get_doi_from_text()
            return doi
        except KeyError:
            doi = self._get_doi_from_text()
            return doi 
        except ValueError:
            print(f"no doi exists")
            return None


    def _get_metadata(self):
        return self.reader.metadata


    def _get_doi_from_text(self):
        first_page = self.reader.pages[0].extract_text()
        match_string = r'10\.\d{4,9}/[-._;()/:a-zA-Z0-9]+'
        dois = re.findall(match_string, first_page)
        if not dois:
            raise ValueError("no DOI on the first page")
        else:
            return dois[0]

    @staticmethod
    def _sanitize_text(text):
        illegal_filename_chars = r"[\/\\\:\*\?\"\<\>\|]"
        journal_title = "Emergency Medicine Clinics"
        new_string = re.sub(illegal_filename_chars, " ", text)
        new_string = re.sub(journal_title, "", new_string)
        new_string = re.sub(r' +', ' ', new_string)
        return new_string


    def _get_crossref_json_file(self):
        crossref_string = f"https://api.crossref.org/works/{self.doi}"
        r = requests.get(crossref_string)
        self.data = r.json()
        self.title = self.data["message"]["title"][0]
        self.author = self.data["message"]["author"][0]["family"]
        self.first_page = self.data["message"]["page"].split("-")[0]
        self.published_year = self.data["message"]["journal-issue"]["published-print"]["date-parts"][0][0]
        self.volume = self.data["message"]["volume"]
        self.issue = self.data["message"]["issue"]
        article_filename_template = f"{self.volume}-{self.issue}-{self.first_page} {self.author} {self.published_year} {self.title}"
        self.article_filename = self._sanitize_text(article_filename_template)

        return self.data

    def rename(self):
        base_dir = Path("data/processed")
        filename = self.article_filename + ".pdf"
        full_path = base_dir / filename
        shutil.copy(self.filepath, full_path)




# get a PDF to read
# filepath = "./../data/1-s2.0-S073386272500015X.pdf"
# paper = Paper(filepath)
# print(paper.doi)
# print(paper.article_title)
