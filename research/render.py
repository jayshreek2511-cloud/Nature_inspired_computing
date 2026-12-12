import win32com.client as c,pathlib
w=c.DispatchEx('Word.Application')
w.Visible=False;w.DisplayAlerts=0
try:
 p=pathlib.Path(__file__).resolve().with_name('NIC_AAT_WOA_vs_GWO_Final.docx')
 if p.exists():
  d=w.Documents.Open(str(p),ReadOnly=True,AddToRecentFiles=False)
  d.Repaginate()
  d.ExportAsFixedFormat(str(p.with_suffix('.pdf')),17)
  d.Close(False)
 print(w.Version)
finally:w.Quit()
