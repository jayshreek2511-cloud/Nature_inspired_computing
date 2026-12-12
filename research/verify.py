from pathlib import Path
import os,pymupdf as fitz,pandas as pd,numpy as np
from docx import Document
os.chdir(Path(__file__).parent)
pdf=fitz.open(next(Path().glob('*.pdf')))
doc=Document(next(Path().glob('*.docx')))
assert len(pdf)==32 and len(doc.sections)==3
for i,page in enumerate(pdf):
 words=page.get_text('words')
 assert all(65<x[0] and x[2]<530 for x in words)
 foot=[w for w in words if w[1]>785]
 if not i:assert not foot
 else:
  assert foot[-1][0]>490 and foot[-1][4]==(['','i','ii'][i] if i<3 else str(i-2))
  assert 'Department of Machine Learning' in page.get_text()
for i,r in enumerate(doc.tables[2].rows[3:],1):
 assert ('Chapter '+str(i)+' ' if i<=12 else 'REFERENCES').lower() in pdf[int(r.cells[2].text)+2].get_text().lower()
for name,n in [('baseline',240),('sensitivity',1200)]:
 a=pd.read_csv(name+'.csv');h=pd.read_csv(name+'_history.csv')
 assert len(a)==n and len(h)==n and (a.calls==501*a.N).all()
 assert (a.groupby(['case','function','seed']).algorithm.nunique()==2).all()
 assert np.array_equal(a.final,h['500']) and np.array_equal(a.best,h.iloc[:,4:].min(axis=1))
 assert (a.success==(a.final.abs()<=1e-6)).all()
 print(name,n,'runs validated')
print(len(doc.tables),'native tables, 12 chapter starts, references and 32 pages checked')
print('Word and PDF output checks passed')
