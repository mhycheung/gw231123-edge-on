# t06 S1 check: H1 overlap of the max-L strain with lines of sight 2-20 deg away (continuity). Run from the repo root.
import sys; sys.path.insert(0, "tasks/t06-merger-incl-flexibility/S1")
import numpy as np, flex_plots as fp
from merger_inclination.waveform import evaluate
from merger_inclination.frames import line_of_sight, angle_between, tangent_basis
from merger_inclination.inclination import z_copr
p = fp.ml_sample(); wf = evaluate(p); N0 = line_of_sight(p["iota"], p["phase"]); z0=z_copr(wf,0.0)
rng = np.random.default_rng(1); u,v = tangent_basis(N0)
t, s0 = fp.detector_strain(wf, p, N0[None])
def zc(f): 
    # dominant period from zero crossings in -150..-60 ms
    m=(t<-60); x=f[m]; c=np.where(np.diff(np.sign(x))!=0)[0]; return 2*np.mean(np.diff(t[m][c]))
print("ML period H1 ms", zc(s0["H1"][0]), "z.N deg", np.degrees(angle_between(z0,N0)))
for ang in [2,5,10,20]:
    a=np.radians(ang); 
    for k in range(3):
        b=rng.uniform(0,2*np.pi); N=np.cos(a)*N0+np.sin(a)*(np.cos(b)*u+np.sin(b)*v)
        _, s = fp.detector_strain(wf,p,N[None]); h=s["H1"][0]; 
        ov=np.dot(h,s0["H1"][0])/np.linalg.norm(h)/np.linalg.norm(s0["H1"][0])
        print(ang, k, "period", round(zc(h),1), "overlap H1", round(ov,3), "iotaQ0", round(np.degrees(angle_between(z0,N)),1))
# period of the band-0 draws
rng=np.random.default_rng(0); N,_=fp.draw_N(z0,(0,10),60,rng); _,s=fp.detector_strain(wf,p,N)
print("band0 periods median", np.median([zc(h) for h in s["H1"]]))
