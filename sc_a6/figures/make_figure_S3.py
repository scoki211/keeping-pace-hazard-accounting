"""The eight retained regime slices are rendered on the main-figure colour scale."""
import matplotlib.pyplot as plt
from . import common as c, style as s, maps


def main():
    s.apply();fig=plt.figure(figsize=(s.WIDTH_MM/25.4,250/25.4))
    grid=fig.add_gridspec(4,2,left=.10,right=.965,bottom=.20,top=.90,hspace=.68,wspace=.22)
    rows=[]
    for i,law in enumerate(s.LAWS):
        for j,alpha in enumerate((.7,1.5)):
            ax=fig.add_subplot(grid[i,j]);letter='ABCDEFGH'[i*2+j]
            rows.extend(maps.draw(ax,alpha,law,letter))
            s.panel(ax,letter,s.LABELS[law]+'; \u03b1 = '+c.sci(alpha))
    maps.legend(fig,y=.994,declining=True)
    colour=maps.colorbar(fig,[.25,.078,.54,.009])
    return c.save(fig,'Figure_S3',rows,dict(map_scale=colour,map_cells=240,
                  rows='encounter_law',columns='alpha'))


if __name__=='__main__':main()
