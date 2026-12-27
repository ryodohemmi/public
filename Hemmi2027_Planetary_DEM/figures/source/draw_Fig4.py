# SPDX-License-Identifier: Apache-2.0
"""Draw the schematic in Figure 4. Coordinates are illustrative, in arbitrary units."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.lines import Line2D
from PIL import Image
import numpy as np

here = Path(__file__).resolve().parent
out = here.parent / "final" if here.name == "source" else here
out.mkdir(exist_ok=True)
navy, sea, rust, gray = "#16324B", "#00756E", "#AF491C", "#526577"
plt.rcParams.update({"font.family":"DejaVu Sans", "font.size":9.7, "text.color":navy,
                     "pdf.fonttype":42, "svg.fonttype":"none", "svg.hashsalt":"rimwall"})
x = np.array([-1,-.78,-.51,-.27,0,.27,.51,.78,1])
z = np.array([1,.87,.24,.045,0,.045,.24,.87,1])
raised = np.array([1,.87,.54,.39,.36,.39,.54,.87,1])
wall = np.array([1,.92,.73,.13,0,.045,.24,.87,1])
i, j = 1, 2
h = x[j]-x[i]
def depth(p):
    return (p[0]+p[-1])/2-p[4]
assert np.all(z[[0,8]] == raised[[0,8]]) and depth(z)>depth(raised)
assert np.all(z[[0,4,8]] == wall[[0,4,8]]) and depth(z)==depth(wall)
assert h>0 and (z[i]-z[j])/h > (wall[i]-wall[j])/h
fig, axes = plt.subplots(2,2,figsize=(7.2,4.32))
fig.subplots_adjust(left=.028,right=.972,top=.889,bottom=.163,wspace=.115,hspace=.52)
a,b,c,d=axes.flat
for ax,title in zip(axes.flat,["a   Only the rims are sampled","b   Rims and floor fix the depth",
                               "c   Same depth, different walls","d   One baseline, two slopes"]):
    ax.axis("off")
    ax.set_title(title,fontsize=10.6,fontweight="bold",pad=6,loc="left")
    ax.set(xlim=(-1.08,1.08),ylim=(-.12,1.12))
solid=dict(color=navy,lw=2.05,solid_capstyle="round")
dash=dict(color=rust,lw=1.85,ls=(0,(3.2,1.6)))
guide=dict(color=gray,ls=(0,(2,2)),lw=.95,zorder=0)
def dim(ax,p,q,color=gray):
    ax.annotate("",xy=p,xytext=q,arrowprops=dict(arrowstyle="<->",color=color,lw=1.1,
                shrinkA=0,shrinkB=0,mutation_scale=10))
for ax in [a,b,c]:
    ax.plot(x,z,**solid)
    ids=[0,8] if ax==a else [0,4,8]
    ax.plot(x[ids],z[ids],"o",mfc=sea,mec="white",mew=.75,ms=7.5,zorder=6)
a.plot(x[1:8],raised[1:8],**dash)
dim(a,(0,.01),(0,.35),rust)
a.text(.065,.185,"δ",va="center",color=rust,fontsize=11)
b.plot([-1,1],[1,1],**guide)
dim(b,(0,.06),(0,.99),sea)
b.text(.06,.61,"Depth",va="center",color=sea)
c.plot(x[:5],wall[:5],**dash)
c.axvspan(x[i],x[j],facecolor="#E5EDF2",zorder=-2)
for k in (i,j):
    c.plot([x[k]]*2,[-.025,1.08],**guide)
    d.plot([x[k]]*2,[.045,1.045],**guide)
dim(c,(x[i],-.025),(x[j],-.025))
c.text((x[i]+x[j])/2,-.072,"h",ha="center",va="top",style="italic")
d.set(xlim=(x[i]-.057,x[j]+.057),ylim=(-.08,1.18))
d.plot(x[i:j+1],z[i:j+1],**solid)
d.plot(x[i:j+1],wall[i:j+1],**dash)
dim(d,(x[i],.045),(x[j],.045))
d.text((x[i]+x[j])/2,-.005,"h",ha="center",va="top",style="italic")
for k,label in [(i,"x₁"),(j,"x₂")]:
    d.text(x[k],1.026,label,va="bottom",ha="center",size=9.7)
d.text(-.617,.91,"Alternative",ha="center",color=rust)
d.text(-.688,.34,"Original",ha="center",color=navy)
fig.legend([Line2D([],[],**solid),Line2D([],[],**dash),
            Line2D([],[],ls="",marker="o",color=sea,ms=6.5)],
           ["Original profile","Alternative profile","Sampled height"],
           loc="lower center",ncol=3,frameon=False,bbox_to_anchor=(.5,.007),columnspacing=2)
fig.savefig(out/"Fig4.pdf",metadata={"CreationDate":None})
fig.savefig(out/"Fig4.svg",metadata={"Date":None})
fig.savefig(out/"Fig4.png",dpi=610)
with Image.open(out/"Fig4.png") as pic:
    pic.convert("RGB").save(out/"Fig4.tif",dpi=(610,610),compression="tiff_lzw")
plt.close(fig)
