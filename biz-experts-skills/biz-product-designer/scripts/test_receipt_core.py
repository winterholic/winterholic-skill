from pathlib import Path
import os,re,unittest
HEADER='| 날짜 | 영역 | 결정 | 가설 | 성공지표 | 확인 시점 | 뒤집을 조건 | 롤백 | 결과 |'
SEP='|---|---|---|---|---|---|---|---|---|'
TITLE='## 결정 영수증 (사후 채점용 — 지우지 않는다)'
COLS=9
source=Path(os.environ.get('RECEIPT_SOURCE',str(Path(__file__).with_name('decision_receipt.py')))).read_text()
start=source.index('def receipt_table_bounds(')
end=source.index('\ndef is_empty(',start) if '\ndef is_empty(' in source[start:] else len(source)
exec(compile(source[start:end],'<receipt core>','exec'))
ROW='| 2026-12-31 | A | D | H | M | 2027-01-01 | R | RB |  |'
class Cases(unittest.TestCase):
    def test_empty_result_kept(self):
        rows,errors=parse_table(f'{HEADER}\n{SEP}\n{ROW}\n')
        self.assertFalse(errors);self.assertEqual(rows[0]['result'],'')
    def test_other_tables_and_fences_ignored(self):
        text=f'| unrelated | heading |\n|---|---|\n| one | two |\n\n```md\n{HEADER}\n{SEP}\n{ROW}\n```\n\n{HEADER}\n{SEP}\n{ROW}\n\n## Outro\n'
        rows,errors=parse_table(text);self.assertEqual(len(rows),1);self.assertFalse(errors)
        updated=insert_receipt_row(text,ROW.replace(' | D |',' | D2 |'))
        self.assertEqual(len(parse_table(updated)[0]),2);self.assertTrue(updated.endswith('\n## Outro\n'))
    def test_missing_header(self):
        self.assertTrue(parse_table('| A | B |\n')[1]);self.assertIn(HEADER,insert_receipt_row('plain',ROW))
    def test_malformed(self):
        for tail in ('| only | two |','| broken'):
            text=f'{HEADER}\n{SEP}\n{tail}\n'
            self.assertTrue(parse_table(text)[1]);self.assertRaises(ValueError,insert_receipt_row,text,ROW)
    def test_duplicate_header(self):
        text=f'{HEADER}\n{SEP}\n\n{HEADER}\n{SEP}\n'
        self.assertTrue(parse_table(text)[1]);self.assertRaises(ValueError,insert_receipt_row,text,ROW)
    def test_bad_separator(self):
        self.assertTrue(parse_table(f'{HEADER}\n|--|\n')[1])
    def test_no_trailing_newline(self):
        text=f'{HEADER}\n{SEP}\n{ROW}'
        self.assertEqual(len(parse_table(insert_receipt_row(text,ROW))[0]),2)
if __name__=='__main__':unittest.main()
