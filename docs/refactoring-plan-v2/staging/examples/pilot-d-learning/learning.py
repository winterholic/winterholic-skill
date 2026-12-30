"""Synthetic spreadsheet learning pilot. Requires artifact_tool; no learner data."""
import sys, json, hashlib
from pathlib import Path
from artifact_tool import Workbook, SpreadsheetFile

OUT=Path(sys.argv[1]); OUT.mkdir(parents=True,exist_ok=True)
BASE=[('A01','North',120),('A02','South',80),('A03','North',None),('A04','South',0),('A05','North',30),('A06','East',None)]
TRANSFER=[('B01','Studio',0),('B02','Field',75),('B03','Studio',None),('B04','Field',25),('B05','Field',None),('B06','Reserve',None),('B07','Studio',50)]
TASKS=['Total known amount','Known observations','Missing observations','Explicit zeros','Selected group total','Selected group known count','Selected group mean']

def oracle(rows, group):
    known=[a for _,_,a in rows if a is not None]
    subset=[a for _,g,a in rows if g==group and a is not None]
    return [sum(known),len(known),len(rows)-len(known),sum(a==0 for a in known),sum(subset),len(subset),sum(subset)/len(subset) if subset else 'No observations']

def formulas(n,alt=False):
    e=n+3; a=f'C4:C{e}'; g=f'B4:B{e}'; k=f'D4:D{e}';
    if alt:
        selected='+' .join(f'IF(B{i}=$G$3,SUM(C{i}),0)' for i in range(4,e+1))
        count='+' .join(f'IF(B{i}=$G$3,D{i},0)' for i in range(4,e+1))
        total='='+ '+'.join(f'SUM(C{i})' for i in range(4,e+1))
    else: selected=f'SUMIF({g},$G$3,{a})'; count=f'SUMIF({g},$G$3,{k})'; total=f'=SUM({a})'
    return [total,f'=SUM({k})',f'=COUNTA(A4:A{e})-G6',f'=COUNTIFS({a},0,{k},1)','='+selected,'='+count,'=IF(G10=0,"No observations",G9/G10)']

def sheet(wb,name,rows,group,solved=False,alt=False):
    s=wb.worksheets.add(name); e=len(rows)+3
    s.merge_cells('A1:G1');s.get_range('A1').values=[[name+' | Amounts and missing values']]
    s.get_range('A2').values=[['Fictional records; blank is unknown, not zero.']]
    s.get_range('A3:D3').values=[['Record ID','Group','Amount','Known flag']]
    s.get_range(f'A4:C{e}').values=[list(r) for r in rows]
    s.get_range('F3:G3').values=[['Selected group',group]]
    s.get_range('F4:G4').values=[['Task','Answer']]
    s.get_range('F5:F11').values=[[t] for t in TASKS]
    if solved:
        s.get_range(f'D4:D{e}').formulas=[[f'=COUNT(C{i})'] for i in range(4,e+1)]
        s.get_range('G5:G11').formulas=[[f] for f in formulas(len(rows),alt)]
    for r in ('A1:G1','A3:D3','F4:G4'):
        s.get_range(r).format={'fill':'#214D52','font':{'bold':True,'color':'#FFFFFF'},'row_height':23}
    for col,width in [('A',17),('B',16),('C',15),('D',15),('E',3),('F',30),('G',22)]:s.get_range(f'{col}1:{col}14').format.column_width=width
    s.get_range(f'C4:C{e}').set_number_format('#,##0.00');s.get_range('G5:G11').set_number_format('#,##0.00')
    s.get_range('G3').format.fill='#D9E9E5';s.get_range('G5:G11').format.fill='#EAF2F0';s.get_range(f'D4:D{e}').format.fill='#EAF2F0'
    return s

def answers(s):return [r[0] for r in s.get_range('G5:G11').values]
def same(a,b):return abs(a-b)<1e-7 if isinstance(a,(float,int)) and isinstance(b,(float,int)) else a==b

def grade(actual,expected):
    if len(actual)!=len(TASKS) or len(expected)!=len(TASKS):raise ValueError('incomplete answer set')
    return [{'task':t,'actual':a,'expected':b,'pass':same(a,b)} for t,a,b in zip(TASKS,actual,expected)]

# Learner workbook does not contain answer sheets.
wb=Workbook.create(); guide=wb.worksheets.add('Start')
guide.get_range('A1:B7').values=[['Learning goal','Use numeric observations without confusing missing and zero.'],['Beginner','Complete Known flag and answers 1–4 on Practice.'],['Advanced','Complete answers 5–7; change the selected group to East.'],['Transfer','Repeat on Transfer with different records and group names.'],['Rule','Count only numeric amounts as known. Use formulas, not fixed answers.'],['No observations','If selected group has no known amounts, report No observations for its mean.'],['Feedback','Check formulas on changed inputs; correct value once does not prove a robust method.']]
guide.get_range('A1:A7').format={'fill':'#214D52','font':{'color':'#FFFFFF','bold':True},'row_height':34};guide.get_range('A1:A7').format.column_width=22;guide.get_range('B1:B7').format.column_width=70;guide.get_range('B1:B7').format.wrap_text=True
sheet(wb,'Practice',BASE,'North');sheet(wb,'Transfer',TRANSFER,'Field');SpreadsheetFile.export_xlsx(wb).save(str(OUT/'practice.xlsx'))

sol=Workbook.create();scenarios=[]
for name,rows,group,alt in [('Primary',BASE,'North',False),('Alternative',BASE,'North',True),('NoData',BASE,'East',False),('Transfer',TRANSFER,'Field',False),('TransferZero',TRANSFER,'Studio',True),('TransferNone',TRANSFER,'Reserve',True)]:
    s=sheet(sol,name,rows,group,True,alt);actual=answers(s);expected=oracle(rows,group);g=grade(actual,expected);assert all(x['pass'] for x in g),(name,g);scenarios.append({'name':name,'method':'alternative' if alt else 'primary','grade':g})
# Same workbook, actual change to an input; check alternative and primary formulas recompute.
changed=[(i,g,250 if i=='A03' else a) for i,g,a in BASE]
for name in ('Primary','Alternative'):
    s=sol.worksheets.get_item(name);s.get_range('C6').values=[[250]];g=grade(answers(s),oracle(changed,'North'));assert all(x['pass'] for x in g),(name,g);scenarios.append({'name':name+'Changed','grade':g});s.get_range('C6').values=[[None]]
# Demonstrate partial credit and hardcoded-answer false positive under original vs changed inputs.
fixed=oracle(BASE,'North'); wrong=[fixed[0],len(BASE),0,2,fixed[4],3,fixed[4]/3]
misconceptions={'wrong_denominator':grade(wrong,fixed),'hardcoded_original':grade(fixed,fixed),'hardcoded_changed':grade(fixed,oracle(changed,'North'))}
assert sum(x['pass'] for x in misconceptions['wrong_denominator'])==2
assert not all(x['pass'] for x in misconceptions['hardcoded_changed'])
SpreadsheetFile.export_xlsx(sol).save(str(OUT/'solutions.xlsx'))
sol.render({'sheet_name':'Primary','range':'A1:G12','scale':1.3}).save(str(OUT/'preview.png'))
report={'scenarios':scenarios,'misconceptions':misconceptions,'files':{n:hashlib.sha256((OUT/n).read_bytes()).hexdigest() for n in ['practice.xlsx','solutions.xlsx','preview.png']},'scope':'actual artifact_tool formula evaluation; independent Python oracle; synthetic inputs; no real learner or native Excel; no external workbook submission evaluation or independent ABC'}
(OUT/'result.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
