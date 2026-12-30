from pathlib import Path
import numpy as np
import scipy, sklearn
from scipy.cluster.hierarchy import linkage,cut_tree,leaves_list
from scipy.spatial.distance import pdist
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score,adjusted_rand_score
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1]
rng=np.random.default_rng(7701)
means=np.array([[-2,-2,2,2],[0,2,-2,0],[2,0,0,-2]])
X=np.repeat(means,30,axis=0)+rng.normal(0,.55,(90,4))
truth=np.repeat(np.arange(3),30)
np.savetxt(root/'data/M77_panel.csv',np.c_[np.arange(1,91),truth,X],delimiter=',',header='id,sim_group,IL6,CRP,IgG,IgA',comments='',fmt=['%d','%d']+['%.8f']*4)
X=np.genfromtxt(root/'data/M77_panel.csv',delimiter=',',skip_header=1)[:,2:]
z=StandardScaler().fit_transform(X)
results=[]
for k in range(2,7):
    f=KMeans(n_clusters=k,n_init=30,random_state=77).fit(z)
    results.append((k,f.inertia_,silhouette_score(z,f.labels_)))
    if k==3: chosen=f
print('k,WSS,silhouette',results)
L=linkage(z,method='ward')
lab=cut_tree(L,n_clusters=3).ravel()
print('ARI kmeans-Ward, truth:',adjusted_rand_score(chosen.labels_,lab),adjusted_rand_score(truth,chosen.labels_))
aris=[]
for i in range(50):
    ix=rng.choice(len(z),72,replace=False)
    sc=StandardScaler().fit(X[ix])
    f=KMeans(n_clusters=3,n_init=20,random_state=i).fit(sc.transform(X[ix]))
    aris.append(adjusted_rand_score(chosen.labels_,f.predict(sc.transform(X))))
print('subsample ARI median,min',np.median(aris),min(aris))
order=leaves_list(L)
fig,ax=plt.subplots(figsize=(6,7))
im=ax.imshow(z[order],aspect='auto',cmap='coolwarm',vmin=-3,vmax=3)
ax.set_xticks(range(4),['IL6','CRP','IgG','IgA'])
ax.set_ylabel('Simulated sample (Ward order)')
ax.set_title('Column-standardized biomarker panel')
fig.colorbar(im,ax=ax,label='z (population SD)')
fig.tight_layout()
# SVG vector rectangles keep the text artifact versionable
fig.savefig(root/'figures/M77_panel_heatmap.svg')
plt.close(fig)
assert max(results,key=lambda x:x[2])[0]==3
assert adjusted_rand_score(truth,chosen.labels_)>.9
print('PASS',np.__version__,scipy.__version__,sklearn.__version__)
