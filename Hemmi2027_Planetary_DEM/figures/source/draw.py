# SPDX-License-Identifier: Apache-2.0
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from PIL import Image
import io,csv
P=Path('figures/final');P.mkdir(exist_ok=True,parents=True)
navy='#16324B';sea='#007870';rust='#B44B20';gray='#526577'
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','text.color':navy,'axes.labelcolor':navy,'xtick.color':gray,'ytick.color':gray,'axes.edgecolor':gray,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42,'svg.fonttype':'none'})
def save(f,i):
 p=P/f'Fig{i}'
 for ext in ['pdf','svg','png']:f.savefig(p.with_suffix('.'+ext),dpi=330)
 b=io.BytesIO();f.savefig(b,format='png',dpi=1000);b.seek(0)
 Image.open(b).convert('RGB').save(p.with_suffix('.tif'),dpi=(1000,1000),compression='tiff_lzw')
 plt.close(f)
def head(a,s):a.set_title(s,loc='left',weight='bold',fontsize=10,pad=8)
x=np.linspace(-3,3,500)
def z(t,w=1):return -np.exp(-(t/w)**4)+.21*np.exp(-((abs(t)-1.32)/.22)**2)
f,ax=plt.subplots(1,2,figsize=(7.15,2.9));f.subplots_adjust(left=.03,right=.975,bottom=.20,top=.82,wspace=.15)
for i,a in enumerate(ax):
 a.plot(x,z(x),c=navy,lw=2,label='Reference')
 a.plot(x,z(x-.48) if not i else -.78*np.exp(-(x/1.16)**2),c=rust,lw=2,ls='--',label='Product')
 a.set(xlim=(-2.6,2.6),ylim=(-1.19,.55),xticks=[],yticks=[])
 a.spines[:].set_visible(False)
 head(a,['a   Horizontal displacement','b   Loss of relief'][i])
 if i==0:
  for t in [-1.32,-.84]:a.plot([t,t],[.23,.47],color=gray,lw=1)
  a.annotate('',(-.84,.4),(-1.32,.4),arrowprops=dict(arrowstyle='<->',color=sea,shrinkA=0,shrinkB=0))
  a.text(-.65,.37,'Rim shift',color=sea,va='center')
 else:
  a.annotate('',(0,-.78),(0,-1),arrowprops=dict(arrowstyle='<->',color=sea,shrinkA=0,shrinkB=0))
  a.text(0,-1.095,'Floor elevation difference',color=sea,ha='center',va='top',fontsize=9,clip_on=False)
f.legend(*ax[0].get_legend_handles_labels(),frameon=False,ncol=2,loc='lower center')
save(f,1)
if Path('figures/source/Europa.csv').is_file():
    f,ax=plt.subplots(1,2,figsize=(7.25,3.45),gridspec_kw={'width_ratios':[1,1.48]})
    f.subplots_adjust(left=.165,right=.965,bottom=.24,top=.83,wspace=.56)
    with open('figures/source/Europa.csv') as fp:data=list(csv.reader(fp))[1:]
    v=np.array([r[1:] for r in data],float)
    y=np.arange(4)[::-1];a,b=ax
    for u in ax:
     u.set(yticks=y,ylim=(-.48,3.55));u.grid(axis='x',alpha=.2);u.set_axisbelow(True)
    head(a,'a   Image plane');head(b,'b   Surface coordinates')
    a.set_yticklabels([r[0] for r in data]);a.barh(y,v[:,0],height=.42,color=sea);a.set(xlim=(0,.7),xlabel='Total RMS (pixels)')
    for j,t in enumerate(v[:,0]):a.text(t+.018,3-j,f'{t:.2f}',va='center',fontsize=9)
    b.set_yticklabels([r[0] for r in data]);b.tick_params(axis='y',labelsize=9);a.tick_params(axis='y',labelsize=9);b.set_xscale('log');b.set(xlim=(40,3500),xlabel='Coordinate RMS (m, log scale)',xticks=[50,100,300,1000,3000],xticklabels=['50','100','300','1000','3000'])
    for j,(c,m,l) in enumerate(zip([navy,rust,sea],'os^',['Latitude','Longitude','Radius'])):
     b.scatter(v[1:,j+1],y[1:]+.14*(1-j),color=c,s=38,marker=m,label=l)
     b.scatter(v[:1,j+1],y[:1]+.14*(1-j),edgecolors=c,facecolors="none",linewidths=1.45,s=38,marker=m)
    b.text(47,3,'Residuals',va='center',fontsize=9,color=gray)
    b.axhline(2.5,color=gray,lw=.8,ls=':')
    b.text(390,1.95,'Uncertainties',va='center',fontsize=9,color=gray)
    f.legend(*b.get_legend_handles_labels(),frameon=False,loc='lower center',ncol=3)
    save(f,2)
else:
    print('Figure 2 skipped. See INPUTS.md to supply the Europa measurements locally.')

def box(a,x,y,w,h,t,fc,tc='white'):
 a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.014,rounding_size=0.05',facecolor=fc,edgecolor='none'))
 a.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=9.6,color=tc,linespacing=1.32)
def arrow(a,x,y,u,v):
 a.annotate('',(u,v),(x,y),arrowprops=dict(arrowstyle='-|>',lw=1.3,color=gray,shrinkA=1,shrinkB=1))
def sheet(h):
 f=plt.figure(figsize=(7.2,h));a=f.add_axes([0,0,1,1]);a.axis('off');a.set(xlim=(0,7.2),ylim=(0,h));return f,a
f,a=sheet(3.86)
box(a,.04,3.05,7.12,.72,'Fix the target area, frame, masks and measurement baseline',navy)
for i,(name,body,end) in enumerate([('Finer terrain','Match grids and sweep\nreference filter width.\nTrim edge support.','Width and dispersion\nwith offsets retained'),('Sparse laser shots','Project footprints.\nMap gaps and compare\nreserved tracks.','Track agreement and\nuntested terrain'),('No finer check','Test image prediction,\nrepeatability and\nprior sensitivity.','Conditional evidence\nand unresolved scales')]):
 x=.05+2.41*i;mid=x+1.14
 arrow(a,mid,3.04,mid,2.79);box(a,x,2.26,2.28,.52,name,sea);box(a,x,.99,2.28,1.22,body,'#EDF3F5',navy)
 arrow(a,mid,.97,mid,.76);box(a,x,.035,2.28,.71,end,navy)
save(f,3)
f,a=sheet(5.1)
box(a,.05,4.49,7.10,.55,'Define the measurement, tolerance, area and reserved observations',navy)
for y,t,c in [(3.60,'Generate and log a version',sea),(2.73,'Inspect development evidence',sea),(1.86,'Fresh reserved observations available?',navy),(.99,'Freeze the version and run the test',navy)]:
 box(a,.05,y,3.52,.49,t,c)
box(a,4.69,3.60,2.31,.49,'Record the reason',rust)
box(a,4.69,2.73,2.31,.49,'Defer and log the gap','#F9ECE6',rust)
box(a,4.69,.99,2.31,.59,'Log the result and retire\nthe test used for revision',rust)
box(a,.05,.045,7.10,.54,'Preserve the outcome for each version, including failures and deferrals',navy)
for x,y,u,v0 in [(1.81,4.47,1.81,4.11),(1.81,3.58,1.81,3.24),(1.81,2.71,1.81,2.37),(1.81,1.84,1.81,1.5),(1.81,.97,1.81,.605),(4.67,3.85,3.59,3.85),(3.59,1.27,4.67,1.27)]:
 arrow(a,x,y,u,v0)
def path(xs,ys):
 a.plot(xs[:-1],ys[:-1],lw=1.25,color=gray)
 arrow(a,xs[-2],ys[-2],xs[-1],ys[-1])
path([3.59,4.12,4.12,4.67],[3.10,3.10,3.68,3.68])
path([3.59,5.92,5.92],[2.10,2.10,2.71])
a.plot([6.55,6.55,7.11,7.11,6.60],[.97,.80,.80,4.29,4.29],lw=1.25,color=gray)
arrow(a,6.60,4.29,6.60,4.11)
for x,y,label,c in [(4.12,4.015,'Rebuild',rust),(3.93,2.94,'Revise',rust),(4.12,1.44,'Revise',rust),(4.12,2.25,'No',rust),(1.33,2.54,'Ready',sea),(1.43,1.67,'Yes',sea),(1.32,.785,'Report',navy)]:
 a.text(x,y,label,ha='center',va='center',fontsize=8.6,color=c)
save(f,'S1')

# The wall-slope schematic can also be drawn independently.
import runpy
runpy.run_path(str(Path(__file__).with_name("draw_Fig4.py")))
