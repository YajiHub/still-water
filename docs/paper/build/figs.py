import json,sys,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
S,OUT=sys.argv[1],sys.argv[2]
plt.rcParams.update({'font.family':'Times New Roman','font.size':9})

def box(ax,x,y,w,h,text,fill='white',lw=1.0,fs=8.5,style='round,pad=0.02'):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=style,fc=fill,ec='black',lw=lw))
    ax.text(x+w/2,y+h/2,text,ha='center',va='center',fontsize=fs,linespacing=1.15)
def arrow(ax,a,b,text='',dash=False,fs=7.5,off=(0,0.03)):
    ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='-|>',lw=0.9,color='black',ls='--' if dash else '-'))
    if text: ax.text((a[0]+b[0])/2+off[0],(a[1]+b[1])/2+off[1],text,ha='center',va='bottom',fontsize=fs)

# ---- Lab 6 Fig 1: pipeline (vertical, one column)
fig,ax=plt.subplots(figsize=(3.4,4.6)); ax.set_xlim(0,10); ax.set_ylim(0,13.6); ax.axis('off')
def lane(y,h,t):
    ax.add_patch(FancyBboxPatch((0.05,y),9.9,h,boxstyle='round,pad=0.02',fc='#f0f0f0',ec='#555',lw=0.7,ls=':'))
    ax.text(0.35,y+h-0.45,t,ha='left',va='center',fontsize=8,weight='bold')
lane(10.6,2.9,'Developer laptop (Windows 11)'); lane(4.3,6.0,'GitHub (free, public repository)'); lane(0.05,3.95,'Ubuntu Server VM (VMware, behind NAT)')
box(ax,0.5,10.9,4.0,1.5,'1. Edit server code;\nnpm test, lint')
box(ax,5.5,10.9,4.0,1.5,'2. git push (SSH)\nfeature branch')
box(ax,0.5,7.6,4.0,1.9,'3. Pull request\n(ruleset protect-main)')
box(ax,5.5,7.6,4.0,1.9,'4. test job, ubuntu-latest:\nnpm ci, lint, typecheck,\n175 tests',fs=8)
box(ax,0.5,4.6,4.0,1.9,'5. Merge to main\n(only if test green)')
box(ax,5.5,4.6,4.0,1.9,'6. Push run: test again,\nthen deploy job queued',fs=8)
box(ax,0.5,0.4,4.0,2.6,'7. Self-hosted runner\n(label deploy) pulls the\njob over outbound\nHTTPS',fs=8)
box(ax,5.5,0.4,4.0,2.6,'8. compose up --build,\nimage tag = commit SHA\n9. /health must report\nthe SHA',fs=8)
arrow(ax,(4.5,11.65),(5.5,11.65)); arrow(ax,(7.5,10.9),(2.5,9.5))
arrow(ax,(4.5,8.55),(5.5,8.55)); arrow(ax,(7.5,7.6),(2.5,6.5),'green',off=(0.6,0.15))
arrow(ax,(4.5,5.55),(5.5,5.55)); arrow(ax,(7.5,4.6),(2.5,3.0),'job',off=(0.4,0.15)); arrow(ax,(4.5,1.7),(5.5,1.7))
ax.annotate('',xy=(9.5,11.2),xytext=(9.5,9.0),arrowprops=dict(arrowstyle='-|>',lw=0.9,ls='--',color='black',connectionstyle='arc3,rad=-0.5'))
ax.text(9.95,10.1,'red',fontsize=7.5,ha='left')
fig.tight_layout(pad=0.2); fig.savefig(OUT+'/lab6-fig1-pipeline.png',dpi=300); fig.savefig(OUT+'/../../pipeline.png',dpi=200); plt.close(fig)

# ---- Lab 6 Fig 2: push-to-live
rows=[r for r in json.load(open(S+'/deploys.json'))]
fig,ax=plt.subplots(figsize=(3.45,2.35))
xs=range(1,len(rows)+1)
cols=['white' if r[2]=='success' else '#888' for r in rows]
hat=['' if r[2]=='success' else '///' for r in rows]
for i,(r,c,h) in enumerate(zip(rows,cols,hat)):
    ax.bar(i+1,r[5]/60,color=c,edgecolor='black',lw=0.6,hatch=h)
ok=sorted(r[5] for r in rows if r[2]=='success'); med=ok[len(ok)//2]/60
ax.axhline(med,ls='--',lw=0.8,color='black'); ax.text(len(rows)+0.4,med+0.9,f'median {med*60:.0f} s',ha='right',fontsize=7.5)
ax.set_xlabel('Deploy run on main (chronological), n = 23'); ax.set_ylabel('Merge to deploy done (min)')
ax.set_xticks([1,5,10,15,20,23]); ax.set_xlim(0.3,len(rows)+0.7)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(fc='white',ec='black',label='deployed (19)'),Patch(fc='#888',ec='black',hatch='///',label='failed, network (4)')],fontsize=7,frameon=False,loc='upper left')
for s in ('top','right'): ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(OUT+'/lab6-fig2-times.png',dpi=300); plt.close(fig)

# ---- Lab 5 Fig 1: screen flow (vertical, one column)
fig,ax=plt.subplots(figsize=(3.4,4.4)); ax.set_xlim(0,10); ax.set_ylim(0,13); ax.axis('off')
box(ax,3.0,11.6,4.0,1.1,'Title = mode select',fs=8)
box(ax,0.1,9.6,3.0,1.2,'Solo:\nLevel Select\n(Locked, stars)',fs=7.5)
box(ax,3.5,9.6,3.0,1.2,'Local Multi-\nplayer (host /\njoin by IP)',fs=7.5)
box(ax,6.9,9.6,3.0,1.2,'Online\n(server URL)',fs=7.5)
box(ax,0.1,7.2,3.0,1.6,'Level n:\ngoal, Reveal,\nCrossing',fs=7.5)
box(ax,0.1,5.0,3.0,1.4,'Pause: Resume,\nRetry, Sound,\nMenu',fs=7.5)
box(ax,0.1,0.3,3.0,1.6,'Win: save,\nResult (stars):\nRetry/Next/Menu',fs=7.5)
box(ax,0.1,2.4,3.0,1.9,'Lose (caught\nor time up):\ncatch shot,\nResult',fs=7.5)
box(ax,4.6,6.8,4.0,1.5,'Lobby (2–4), then\nrace through 5 rooms',fs=7.5)
box(ax,4.6,4.5,4.0,1.4,'Race result:\nplaces, points',fs=7.5)
box(ax,4.6,2.2,4.0,1.4,'Error or disconnect:\nmessage, menu',fs=7.5)
box(ax,4.6,0.3,4.0,1.2,'Settings (from Title)',fs=7.5)
arrow(ax,(4.0,11.6),(1.6,10.8)); arrow(ax,(5.0,11.6),(5.0,10.8)); arrow(ax,(6.0,11.6),(8.4,10.8))
arrow(ax,(1.6,9.6),(1.6,8.8)); arrow(ax,(1.6,7.2),(1.6,6.4))
ax.annotate('',xy=(3.1,3.3),xytext=(3.1,7.6),arrowprops=dict(arrowstyle='-|>',lw=0.9,color='black',connectionstyle='arc3,rad=-0.3'))
ax.annotate('',xy=(3.1,1.1),xytext=(3.1,7.4),arrowprops=dict(arrowstyle='-|>',lw=0.9,color='black',connectionstyle='arc3,rad=-0.45'))
arrow(ax,(5.0,9.6),(6.0,8.3)); arrow(ax,(8.4,9.6),(7.4,8.3)); arrow(ax,(6.6,6.8),(6.6,5.9))
ax.annotate('',xy=(8.6,3.0),xytext=(9.4,9.6),arrowprops=dict(arrowstyle='-|>',lw=0.9,ls='--',color='black',connectionstyle='arc3,rad=-0.2'))
fig.tight_layout(pad=0.2); fig.savefig(OUT+'/lab5-fig1-flow.png',dpi=300); plt.close(fig)

# ---- Lab 5 Fig 2: architecture
fig,ax=plt.subplots(figsize=(3.45,3.1)); ax.set_xlim(0,10); ax.set_ylim(0,10); ax.axis('off')
box(ax,0.2,6.3,9.6,3.5,'',fill='#f2f2f2')
ax.text(5,9.4,'Unity 6.3 client (C#, URP, Android APK)',ha='center',fontsize=8,weight='bold')
box(ax,0.5,7.3,2.8,1.5,'Core:\nGameState,\nProgressRules,\nSaveSystem',fs=7)
box(ax,3.6,7.3,2.8,1.5,'Level:\nLevelController,\nLevelConfig (SO),\nListenerAI',fs=7)
box(ax,6.7,7.3,2.8,1.5,'Net:\nLanRace,\nOnlineLevel-\nController',fs=7)
box(ax,0.5,4.2,4.0,1.4,'save.json in\npersistentDataPath\n(offline, on phone)',fs=7)
box(ax,5.3,4.2,4.4,1.4,'Host phone (Local MP)\nor Colyseus server\n(Node 24, TypeScript)',fs=7)
box(ax,5.3,0.8,4.4,1.9,'circuit room: validates\nmoves, runs Listeners,\ndecides places/points;\n10 Hz snapshots',fs=7)
box(ax,0.5,0.8,4.0,1.9,'GitHub Actions CI;\nRender (internet) or\nVM / laptop (LAN)',fs=7)
arrow(ax,(1.9,7.3),(2.3,5.6),'JSON',off=(-0.6,0)); arrow(ax,(8.1,7.3),(7.5,5.6),'WebSocket',off=(0.9,0))
arrow(ax,(7.5,4.2),(7.5,2.7)); arrow(ax,(4.5,1.75),(5.3,1.75))
fig.tight_layout(); fig.savefig(OUT+'/lab5-fig2-arch.png',dpi=300); plt.close(fig)
print('ok')
