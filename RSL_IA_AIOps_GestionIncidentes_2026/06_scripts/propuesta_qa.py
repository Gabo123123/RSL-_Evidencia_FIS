"""Propuesta preliminar de puntuación QA1-QA5 a partir de señales del texto completo indexado en OpenAlex.
La puntuación final (04_calidad/matriz_QA.xlsx) fue revisada y validada por los autores.
Uso: python 06_scripts/propuesta_qa.py
"""
import os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
import pandas as pd
d=pd.read_csv('05_extraccion/corpus_codificado.tsv',sep='\t',dtype=str).fillna('')
s=pd.read_csv('04_calidad/senales_texto_completo_openalex.csv',dtype=str); s.doi=s.doi.str.lower(); s=s.set_index('doi').astype(int)
rows=[]
for _,r in d.iterrows():
    g=s.loc[r.doi.lower()]; arq=r.ev=='ARQ'; ft=g.has_ft==1; nota=[]
    qa1=1.0
    if arq: qa2=0.0
    elif g.github or g.srccode or g.public: qa2=1.0; nota.append('QA2: código o datos públicos mencionados')
    else: qa2=0.5; nota.append('QA2: sin mención de código/datos públicos' if ft else 'QA2: sin texto completo indexado, verificar')
    qa3=0.0 if arq else (1.0 if (g.dataset or r.ev=='PROD' or r.fig) else 0.5)
    qa4=0.0 if arq else (1.0 if (r.fig or g.baseline) else 0.5)
    if g.ttv or g.lim: qa5=1.0; nota.append('QA5: sección de limitaciones/amenazas detectada')
    elif g.fw: qa5=0.5; nota.append('QA5: solo trabajo futuro')
    elif ft: qa5=0.0; nota.append('QA5: sin limitaciones explícitas')
    else: qa5=0.5; nota.append('QA5: sin texto completo indexado, verificar')
    tot=qa1+qa2+qa3+qa4+qa5
    rows.append([r.key,r.doi,int(ft),qa1,qa2,qa3,qa4,qa5,tot,'; '.join(nota)])
q=pd.DataFrame(rows,columns=['key','doi','ft','QA1','QA2','QA3','QA4','QA5','total','nota'])
q['cat']=q.total.apply(lambda t:'Alta' if t>=4 else ('Media' if t>=3 else 'Baja'))
q.to_csv('04_calidad/propuesta_qa_preliminar.csv',index=False)
print(len(q), q.total.mean().round(2), q.total.std().round(2), q.cat.value_counts().to_dict(), 'sinFT',(q.ft==0).sum())
print(q.groupby('cat').total.agg(['mean','std','min','max']).round(2))
