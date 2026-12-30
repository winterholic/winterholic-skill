"""Read-only structural checks of generated synthetic lab artifacts.
Run generate_office_examples.py from a disposable working directory first,
then python /path/to/verify_office_examples.py generated.
Requires python-docx, python-pptx, PyMuPDF. Optional artifact_tool for
in-memory formula re-evaluation. Not an Office compatibility certification.
"""
from pathlib import Path
import argparse
import hashlib
import json
import xml.etree.ElementTree as E
import zipfile
from docx import Document
from pptx import Presentation
import fitz

def verify(p):
    d = Document(p / "structure.docx")
    s = Presentation(p / "comparison.pptx")
    pdf = fitz.open(p / "columns.pdf")
    ns = {"x": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    with zipfile.ZipFile(p / "formula.xlsx") as z:
        inp = E.fromstring(z.read("xl/worksheets/sheet1.xml"))
        calc = E.fromstring(z.read("xl/worksheets/sheet2.xml"))
        cells = {c.attrib["r"]: c.findtext("x:v", namespaces=ns)
                 for c in inp.findall(".//x:c", ns)}
        formulas = {c.attrib["r"]: {"formula": c.findtext("x:f", namespaces=ns),
                                  "cache": c.findtext("x:v", namespaces=ns)}
                    for c in calc.findall(".//x:c", ns) if c.find("x:f", ns) is not None}
    vals = [float(cells[k]) for k in ["B2", "B3", "B4"] if cells.get(k) is not None]
    assert vals == [10, 0]
    assert formulas["B2"]["formula"] == "SUM(Inputs!B2:B4)"
    assert formulas["B3"]["formula"] == "AVERAGE(Inputs!B2:B4)"
    assert sum(vals) == 10 and sum(vals) / len(vals) == 5
    assert len(d.tables) == 1 and d.tables[0].cell(1, 1).text == "100"
    assert d.sections[0].header.paragraphs[0].text == "Studio sample"
    assert [x.text for x in d.paragraphs if x.style.name == "Heading 1"] == ["Scope", "Limitations"]
    assert len(s.slides) == 3
    assert s.slides[1].shapes[1].table.cell(2, 1).text == "100"
    assert len(pdf) == 1
    raw = pdf[0].get_text()
    assert all(t in raw for t in ["Left A", "Left B", "Right A", "Right B", "Orders    100"])
    # A successful extraction is not an assertion of column reading order.
    expected = ["Left A", "Left B", "Right A", "Right B"]
    order = [v for v in raw.splitlines() if v in expected]
    result = {"docx": {"headings": 2, "tables": 1, "header": "Studio sample"},
              "pptx": {"slides": len(s.slides), "table_cell": "100"},
              "pdf": {"pages": len(pdf), "raw_column_order": order,
                      "column_major_match": order == expected},
              "xlsx": {"formulas": formulas, "observed_numeric": vals,
                       "independent_expected": [sum(vals), sum(vals) / len(vals)]},
              "outputs": {name: {"size": (p / name).stat().st_size,
                                  "sha256": hashlib.sha256((p / name).read_bytes()).hexdigest()}
                          for name in ["structure.docx", "comparison.pptx", "columns.pdf", "formula.xlsx"]}}
    pdf.close()
    return result

def re_evaluate(p):
    from artifact_tool import Blob, SpreadsheetFile
    w = SpreadsheetFile.import_xlsx(Blob.load(str(p / "formula.xlsx")))
    r = w.worksheets.get_item("Calc").get_range("B2:B3")
    initial, formulas = r.values, r.formulas
    # Re-enter identical formulas in memory. Original file is not saved or modified.
    r.formulas = formulas
    actual = r.values
    assert actual == [[10], [5]], actual
    return {"initial": initial, "reentered_formula_values": actual,
            "engine": "artifact_tool", "native_excel": "NOT_RUN"}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("directory", type=Path)
    parser.add_argument("--reevaluate", action="store_true")
    args = parser.parse_args()
    result = verify(args.directory)
    if args.reevaluate:
        result["xlsx_engine"] = re_evaluate(args.directory)
    print(json.dumps(result, ensure_ascii=False, indent=2))
