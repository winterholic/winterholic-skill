"""Unexecuted local fixture generator. Run only with installed libraries
python-docx, python-pptx, openpyxl, reportlab. Outputs are synthetic and new.
No existing user documents touched. No renderer/Excel recalculation here.
"""
from pathlib import Path
from docx import Document
from pptx import Presentation
from pptx.util import Inches
from openpyxl import Workbook
from reportlab.pdfgen import canvas
out=Path("generated")
out.mkdir(exist_ok=True)
d=Document()
d.add_heading("Synthetic study / 합성 문서",0)
d.add_heading("Scope",1)
d.add_paragraph("Original document structure; do not replace unrelated text.")
t=d.add_table(rows=2,cols=2)
t.cell(0,0).text="Metric";t.cell(0,1).text="Value"
t.cell(1,0).text="Orders";t.cell(1,1).text="100"
d.sections[0].header.paragraphs[0].text="Studio sample"
d.add_page_break()
d.add_heading("Limitations",1)
d.add_paragraph("Actual user and renderer verification pending.")
d.save(out/"structure.docx")
p=Presentation()
s=p.slides.add_slide(p.slide_layouts[0])
s.shapes.title.text="Synthetic review"
s.placeholders[1].text="80 to 100 orders"
s=p.slides.add_slide(p.slide_layouts[5])
s.shapes.title.text="Orders +25% (synthetic)"
tbl=s.shapes.add_table(3,2,Inches(1),Inches(2),Inches(7),Inches(1.5)).table
for i,row in enumerate([["Period","Orders"],["A","80"],["B","100"]]):
    for j,v in enumerate(row):tbl.cell(i,j).text=v
s=p.slides.add_slide(p.slide_layouts[1])
s.shapes.title.text="Remaining evidence"
s.placeholders[1].text="No measured impact. No render verification."
p.save(out/"comparison.pptx")
w=Workbook()
a=w.active;a.title="Inputs"
a.append(["key","value"])
a.append(["a",10]);a.append(["b",None]);a.append(["c",0])
b=w.create_sheet("Calc");b.append(["metric","value"])
b.append(["sum","=SUM(Inputs!B2:B4)"])
b.append(["observed mean","=AVERAGE(Inputs!B2:B4)"])
w.save(out/"formula.xlsx")
c=canvas.Canvas(str(out/"columns.pdf"))
c.drawString(48,790,"Synthetic two-column study")
c.drawString(48,750,"Left A")
c.drawString(320,750,"Right A")
c.drawString(48,730,"Left B")
c.drawString(320,730,"Right B")
c.drawString(48,660,"Metric    Value")
c.drawString(48,640,"Orders    100")
c.showPage();c.save()
print("Created synthetic files only. Render, extraction, formula recalculation not checked.")
