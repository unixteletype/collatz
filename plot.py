import csv
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

fig, ax = plt.subplots(figsize=(10,5), layout="constrained")
for name, label, color in [('ones','All ones','#bb4820'),('random','Seeded random','#096b80')]:
    with open(name+'.csv') as f:
        rows = csv.reader(f)
        next(rows)
        x,y,_ = zip(*(map(int,row) for row in rows))
    print(name, max(y), x[y.index(max(y))], x[-1])
    ax.plot(x,y,color=color,label=label,lw=2)
    ax.scatter(x[-1],1,color=color,clip_on=False,zorder=4)
    ax.annotate(f'{x[-1]:,}',(x[-1],1),xytext=(-4,25) if name=='ones' else (8,12),textcoords='offset points',
                ha='right' if name=='ones' else 'left',color=color,weight='bold')
ax.set(xlim=(0,28000000), ylim=(0,3500000),xlabel='Ordinary Collatz steps',ylabel='Bit length')
ax.set_title('Two 2,000,000-bit starts, both ending at 1',loc='left',weight='bold',pad=16)
for axis in (ax.xaxis,ax.yaxis):
    axis.set_major_formatter(FuncFormatter(lambda v,_: f'{v/1e6:g}M' if v else '0'))
ax.grid(alpha=.2)
ax.spines[['top','right']].set_visible(False)
ax.legend(frameon=False)
fig.savefig('large.png',dpi=170)
