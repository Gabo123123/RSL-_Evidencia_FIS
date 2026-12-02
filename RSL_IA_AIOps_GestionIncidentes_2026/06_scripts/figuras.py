"""Regenera las figuras del artículo en blanco y negro (escala de grises con tramas, sin color).
Uso (desde la raíz del repositorio):  python 06_scripts/figuras.py
Entrada: 05_extraccion/corpus_codificado.tsv   Salida: 07_figuras/*.png (300 ppp, modo L) y 07_figuras/fig1_prisma.svg
"""
import os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
import pandas as pd, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
plt.rcParams.update({'hatch.linewidth':0.6,'font.family':'DejaVu Sans','font.size':8,'axes.edgecolor':'black','axes.labelcolor':'black','xtick.color':'black','ytick.color':'black'})
d=pd.read_csv('05_extraccion/corpus_codificado.tsv',sep='\t',dtype=str).fillna('')
# Fig 2 stacked bars technique by year
fam=[('ML','Aprendizaje automático clásico',('#1a1a1a','')),('DL','Aprendizaje profundo',('#7a7a7a','')),('LLM','Modelos de lenguaje (BERT/LLM/RAG/agentes)',('white','////')),('OTR','Otros (difuso, RL, causal, estadístico)',('#d0d0d0','...'))]
years=[str(y) for y in range(2019,2027)]
ct=pd.crosstab(d.year,d.tec).reindex(years).fillna(0)
fig,ax=plt.subplots(figsize=(3.5,2.6),dpi=300)
bottom=[0]*len(years)
for k,lab,c in fam:
    v=ct.get(k,pd.Series(0,index=years)).values
    ax.bar(years,v,bottom=bottom,color=c[0],hatch=c[1],label=lab,width=0.7,edgecolor='black',linewidth=0.6)
    bottom=[b+x for b,x in zip(bottom,v)]
for i,b in enumerate(bottom): ax.text(i,b+0.4,int(b),ha='center',fontsize=7,color='black')
ax.set_ylabel('N.° de estudios'); ax.spines[['top','right']].set_visible(False)
ax.yaxis.grid(True,color='#cccccc',linewidth=0.6); ax.set_axisbelow(True)
ax.legend(fontsize=6,frameon=False,loc='upper left')
ax.set_ylim(0,max(bottom)+4)
fig.tight_layout(); fig.savefig('07_figuras/fig2_tecnicas_por_anio.png',dpi=300); plt.close()
# Fig 3 heatmap task x domain
t=d.assign(task=d.task.str.split(',')).explode('task').reset_index(drop=True)
tn={'DET':'Detección de anomalías','PRED':'Predicción de fallos/incidentes','CLS':'Clasificación y priorización','RCA':'Análisis de causa raíz','ALR':'Reducción de alertas','REM':'Remediación/recomendación','RES':'Tiempo de resolución/SLA'}
dn={'CLD':'Cloud','NET':'Redes','ITSM':'ITSM','EDGE':'HPC/edge'}
m=pd.crosstab(t.task,t.dom).reindex(index=list(tn),columns=list(dn)).fillna(0)
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
cmap=LinearSegmentedColormap.from_list('g',['#ffffff','#d9d9d9','#a6a6a6','#6e6e6e','#3a3a3a','#111111'])
fig,ax=plt.subplots(figsize=(3.5,2.7),dpi=300)
ax.imshow(m.values,cmap=cmap,aspect='auto')
for i in range(m.shape[0]):
    for j in range(m.shape[1]):
        v=int(m.values[i,j]); ax.text(j,i,v if v else '–',ha='center',va='center',fontsize=7,color='white' if v>=15 else 'black')
ax.set_xticks(range(len(dn)),list(dn.values()),fontsize=6.5); ax.set_yticks(range(len(tn)),list(tn.values()),fontsize=6.5)
ax.tick_params(length=0); [s.set_visible(False) for s in ax.spines.values()]
ax.set_xticks(np.arange(-.5,len(dn)),minor=True); ax.set_yticks(np.arange(-.5,len(tn)),minor=True)
ax.grid(which='minor',color='black',linewidth=0.6); ax.tick_params(which='minor',length=0)
fig.tight_layout(); fig.savefig('07_figuras/fig3_tarea_dominio.png',dpi=300); plt.close()
# Fig 1 PRISMA
fig,ax=plt.subplots(figsize=(7.0,6.4),dpi=300); ax.set_xlim(0,100); ax.set_ylim(12,100); ax.axis('off')
def box(x,y,w,h,txt,fc='white',fs=6.3,bold=False):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.25,rounding_size=0.8',fc=fc,ec='black',lw=0.7))
    ax.text(x+w/2,y+h/2,txt,ha='center',va='center',fontsize=fs,wrap=True,fontweight='bold' if bold else 'normal')
def arr(x1,y1,x2,y2): ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='-|>',lw=0.7,color='black'))
box(2,93,62,6,'Identificación de estudios mediante bases de datos',fc='#e6e6e6',bold=True,fs=6)
box(68,93,30,6,'Identificación por otros\nmétodos (bola de nieve)',fc='#e6e6e6',bold=True,fs=5.8)
for y,l in [(78,'Identificación'),(52,'Cribado'),(18,'Inclusión')]: pass
box(2,78,28,12,'Registros identificados (n = 1625):\nScopus (n = 1034)\nWeb of Science (n = 591)')
box(35,78,29,12,'Excluidos antes del cribado:\nFiltros nativos de periodo, área,\ntipo, idioma y acceso\nabierto (n = 1371)\nDuplicados (n = 62)')
box(2,64,28,9,'Registros cribados por título\ny resumen (n = 192)')
box(35,64,29,9,'Registros excluidos (n = 109):\nEX2 (n = 14); EX6/EX8 (n = 95)')
box(2,50,28,9,'Estudios evaluados a texto\ncompleto (n = 83)')
box(35,50,29,9,'Excluidos a texto completo (n = 2):\nEX6 (n = 1); EX8 (n = 1)')
box(2,36,28,9,'Estudios elegibles (n = 81)')
box(35,36,29,9,'Excluidos por reevaluación de IN8,\nno primarios (n = 9):\nrevisiones, tutoriales\ny artículos invitados')
box(68,77,30,13,'Ronda 1 (72 semillas):\nreferencias (n = 2130) y citas (n = 1214)\nRegistros únicos nuevos (n = 3266)\nNo recuperados (n = 41); excluidos por\nfiltros IN1–IN5, IN7 y DOI (n = 2627)\nExcluidos por palabras clave (n = 394)',fs=5.5)
box(68,66,30,9,'Ronda 1 cribada (n = 204)\nExcluidos en título/resumen (n = 160)\nExcluidos en elegibilidad (n = 26)\nIncluidos ronda 1 (n = 18)',fs=5.5)
box(68,50,30,14,'Ronda 2 (18 semillas):\nregistros nuevos (n = 1476)\nNo recuperados (n = 24)\nFiltros (n = 1178)\nPalabras clave (n = 139)\nExcluidos en título/resumen (n = 128)\nIncluidos ronda 2 (n = 7)',fs=5.5)
box(68,32,30,16,'Ronda 3 (7 semillas):\nregistros únicos nuevos (n = 486)\nNo recuperados (n = 6); filtros (n = 393)\nPalabras clave (n = 38)\nExcluidos en título/resumen (n = 16)\nExcluidos en elegibilidad (n = 22):\nEX3 (n = 11); priorización (n = 11)\nIncluidos ronda 3 (n = 11)',fs=5.5)
box(18,14,64,12,'Estudios incluidos en la revisión (n = 108)\nBases de datos (n = 72) + bola de nieve (n = 36)',fc='#d0d0d0',fs=7,bold=True)
arr(16,78,16,73); arr(30,84,35,84); arr(16,64,16,59); arr(30,68.5,35,68.5); arr(16,50,16,45); arr(30,54.5,35,54.5); arr(30,40.5,35,40.5)
arr(16,36,30,26); arr(83,77,83,75); arr(83,66,83,64); arr(83,50,83,48); arr(83,32,70,26)
for y,l in [(84,'Identificación'),(61,'Cribado'),(40,'Elegibilidad'),(20,'Inclusión')]:
    ax.text(-1.5,y,l,rotation=90,ha='center',va='center',fontsize=6.5,color='black')
fig.savefig('07_figuras/fig1_prisma.png',dpi=300,bbox_inches='tight'); fig.savefig('07_figuras/fig1_prisma.svg',bbox_inches='tight'); plt.close()
# Conversión final a escala de grises (modo L): ningún píxel conserva color
from PIL import Image
for f in ['fig1_prisma','fig2_tecnicas_por_anio','fig3_tarea_dominio']:
    p=f'07_figuras/{f}.png'; Image.open(p).convert('L').save(p,dpi=(300,300))
print('Figuras generadas en 07_figuras/ (blanco y negro)')
