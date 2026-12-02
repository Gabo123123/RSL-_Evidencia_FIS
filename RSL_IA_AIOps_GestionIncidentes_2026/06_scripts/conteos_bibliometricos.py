"""Conteos bibliométricos y de codificación del corpus final (N = 108).
Uso (desde la raíz del repositorio):  python 06_scripts/conteos_bibliometricos.py
Entrada: 05_extraccion/corpus_codificado.tsv   Salida: pantalla y 05_extraccion/conteos_bibliometricos.xlsx
"""
import os
import pandas as pd
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
d=pd.read_csv('05_extraccion/corpus_codificado.tsv',sep='\t',dtype=str).fillna('')
ORIG={'0':'Bases de datos','1':'Bola de nieve R1','2':'Bola de nieve R2','3':'Bola de nieve R3'}
def multi(col):
    return d[col].str.split(',').explode().str.strip().loc[lambda s:s!=''].value_counts()
tablas={
 'Por año':d.year.value_counts().sort_index(),
 'Por origen':d['round'].map(ORIG).value_counts(),
 'Familia de técnica':d.tec.value_counts(),
 'Fuente de datos':multi('dat'),
 'Dominio':d.dom.value_counts(),
 'Tarea':multi('task'),
 'Entorno de evaluación':d.ev.value_counts(),
 'Compara con tradicional':d.ct.map({'1':'Sí','0':'No'}).value_counts(),
 'XAI':d.xai.map({'1':'Sí','0':'No'}).value_counts(),
 'Países (afiliación)':multi('cc'),
 'Acceso abierto':d.oa.value_counts(),
 'Revista':d.venue.value_counts(),
}
print(f'Corpus: {len(d)} estudios')
with pd.ExcelWriter('05_extraccion/conteos_bibliometricos.xlsx') as xw:
    for k,s in tablas.items():
        t=s.rename_axis('Categoría').reset_index(name='n'); t['%']=(t.n/len(d)*100).round(1)
        t.to_excel(xw,sheet_name=k[:31],index=False)
        print(f'\n== {k} ==\n'+t.head(15).to_string(index=False))
