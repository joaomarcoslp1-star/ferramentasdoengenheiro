import json
from pypdf import PdfReader, PdfWriter
from pypdf.generic import DictionaryObject, NameObject, TextStringObject, NumberObject, ArrayObject, FloatObject, BooleanObject
pos=json.load(open('pos.json'))
r=PdfReader('base.pdf'); w=PdfWriter(); w.append(r)
page=w.pages[0]; H=float(page.mediabox.height); k=72/96
font=DictionaryObject({NameObject('/Type'):NameObject('/Font'),NameObject('/Subtype'):NameObject('/Type1'),NameObject('/BaseFont'):NameObject('/Helvetica'),NameObject('/Encoding'):NameObject('/WinAnsiEncoding')})
fref=w._add_object(font)
fields=ArrayObject(); annots=page.get('/Annots') or ArrayObject()
def rect(p,pad=2):
    return ArrayObject([FloatObject(p['left']*k),FloatObject(H-p['bottom']*k+1),FloatObject(p['right']*k),FloatObject(H-p['top']*k+pad)])
for fid,nome,ft,fs in [('f_empresa','Empresa','/Tx',11),('f_valor','Valor','/Tx',16),('f_nome','Nome e cargo','/Tx',10),('f_data','Data','/Tx',10),('f_assin','Assinatura','/Sig',0)]:
    d=DictionaryObject({NameObject('/Type'):NameObject('/Annot'),NameObject('/Subtype'):NameObject('/Widget'),NameObject('/FT'):NameObject(ft),
        NameObject('/T'):TextStringObject(nome),NameObject('/Rect'):rect(pos[fid]),NameObject('/F'):NumberObject(4),NameObject('/P'):page.indirect_reference})
    if ft=='/Tx':
        d[NameObject('/DA')]=TextStringObject(f'/Helv {fs} Tf 0 0 0 rg'); d[NameObject('/TU')]=TextStringObject(nome)
    ref=w._add_object(d); fields.append(ref); annots.append(ref)
page[NameObject('/Annots')]=annots
w._root_object[NameObject('/AcroForm')]=DictionaryObject({NameObject('/Fields'):fields,NameObject('/NeedAppearances'):BooleanObject(True),
    NameObject('/DA'):TextStringObject('/Helv 10 Tf 0 g'),NameObject('/DR'):DictionaryObject({NameObject('/Font'):DictionaryObject({NameObject('/Helv'):fref})})})
w.add_metadata({'/Title':'Proposta: vídeo 3D técnico do seu equipamento','/Author':'Ferramentas do Engenheiro'})
w.write('Proposta video 3D Ferramentas do Engenheiro.pdf')
print({k:v.get('/FT') for k,v in PdfReader('Proposta video 3D Ferramentas do Engenheiro.pdf').get_fields().items()})
