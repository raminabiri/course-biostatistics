from pathlib import Path
import numpy as np
rng=np.random.default_rng(7502)
n=240
f=rng.normal(size=(n,2))
L=np.array([[.85,.10],[.8,.12],[.75,.05],[.08,.85],[.10,.8],[.05,.75]])
x=f@L.T+rng.normal(size=(n,6))*np.sqrt(1-(L**2).sum(1))
np.savetxt(Path(__file__).resolve().parents[1]/'data'/'M75_biomarker_panel.csv',np.column_stack([np.arange(1,n+1),x]),delimiter=',',header='id,IL6,CRP,TNF,IgG,IgA,IgM',comments='',fmt=['%d']+['%.8f']*6)
