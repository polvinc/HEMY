import json,os,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.path import Path; from matplotlib.patches import PathPatch
O=json.load(open('coupe.json')); plt.rcParams.update({'font.family':'Arial','font.size':15})
fig,ax=plt.subplots(1,2,figsize=(19,8.4),sharey=True)
def pose(a,faces,dz,**k):
    for f in faces:
        v=[];c=[]
        for w in f: w=np.array(w)-[0,dz]; v+=list(w)+[w[0]]; c+=[Path.MOVETO]+[Path.LINETO]*(len(w)-1)+[Path.CLOSEPOLY]
        a.add_patch(PathPatch(Path(v,c),**k))
def fl(a,p,d,t,co,tp,ha='center'): a.annotate('',xy=(p[0]+d[0],p[1]+d[1]),xytext=p,arrowprops=dict(arrowstyle='-|>,head_width=.5,head_length=.9',lw=4,color=co),zorder=9); a.text(*tp,t,color=co,ha=ha,va='center',fontsize=15,weight='bold',zorder=10)
for a,n,dz,ti in((ax[0],'v20',0,'Platine v2.0 : perçage fermé au bout'),(ax[1],'v22',2,'Kit Platine : perçage ouvert')):
    pose(a,O[n+'_levres'],dz,fc='#dfe5ee',ec='#9aa7bb',lw=1.2,zorder=1); pose(a,O[n+'_platine'],dz,fc='#8fa3c4',ec='#33415c',lw=1.6,zorder=2,hatch='//'); pose(a,O[n+'_mors'],dz,fc='#f0c36a',ec='#8a6212',lw=1.6,zorder=3)
    y0=22.5 if n=='v20' else 25.5
    fl(a,(27,17.2),(0,7.6),'les lèvres retiennent le mors\n(1 500 N, côté intérieur)','#c2281d',(23,35.6)); a.plot([27,24],[25.4,33.6],color='#c2281d',lw=1.2,zorder=8)
    fl(a,(48,14.2),(0,-7.6),'','#c2281d',(0,0)); a.text(46.5,-2.6,'le mors appuie vers le bas (950 N)',color='#c2281d',ha='center',weight='bold',zorder=10)
    fl(a,(61,11),(-8.5,0),'molette\n1 700 N','#1d4fa8',(64.3,11)); fl(a,(21,25.9),(11.6,2.2),'','#1d4fa8',(0,0)); a.text(20.3,26.4,'la queue d\'aronde\npousse le mors',color='#1d4fa8',ha='right',va='center',weight='bold'); a.add_patch(plt.Rectangle((y0,17.45),(37.5 if n=='v20' else 41.5)-y0,6.6,fc='#76808f',alpha=.85,ec='#33415c',lw=1.6,zorder=5)); a.text(33.2 if n=='v20' else 35.6,20.6,'lèvres',fontsize=15,color='white',weight='bold',ha='center',va='center',zorder=7)
    if n=='v20': a.annotate('voûte de 2 mm :\nelle aide un peu',xy=(44,30),xytext=(53,37),fontsize=15,ha='center',arrowprops=dict(arrowstyle='-',lw=1.2)); 
    else: a.add_patch(plt.Rectangle((41.5,29),8.5,1.2,fill=False,ec='#555',ls=(0,(4,3)),lw=1.8,zorder=6)); a.annotate('voûte retirée :\nil ne serait resté que 1,2 mm',xy=(46,30.2),xytext=(53,37),fontsize=15,ha='center',arrowprops=dict(arrowstyle='-',lw=1.2))
    a.set_title(ti,fontsize=20,weight='bold',pad=14); a.set_xlim(6,69); a.set_ylim(-4.5,40); a.set_aspect('equal'); a.axis('off')
fig.text(.5,.045,'Coupe dans l\'axe d\'un mors. Jaune : le mors. Bleu : la platine en coupe. Gris : les deux lèvres, de chaque côté du mors. Efforts calculés pour une molette serrée à 2 N·m, rien n\'a été essayé.',ha='center',fontsize=15)
plt.subplots_adjust(left=.01,right=.99,top=.9,bottom=.08,wspace=.02); plt.savefig(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/pictures/platine-serrage.png',dpi=110,facecolor='white')
