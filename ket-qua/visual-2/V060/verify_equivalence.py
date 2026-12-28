import numpy as np
rng=np.random.default_rng(42)
def norm(x):return x/np.linalg.norm(x,axis=-1,keepdims=True)
err=[]
for _ in range(200):
 q=norm(rng.normal(size=512));d=rng.normal(size=(49,512));u=norm(np.sqrt(rng.random(size=12)));t=norm(np.sqrt(rng.random((49,12))))
 combined=d.T@t; single=norm(combined.ravel())@norm(np.outer(q,u).ravel())
 manual=((d@q)*(t@u)).sum()/np.linalg.norm(combined)
 err.append(abs(single-manual));assert abs(single-manual)<1e-12
 # Marginal must factorize into the two separate cosines.
 marginal=norm(np.outer(d.sum(0),t.mean(0)).ravel())@norm(np.outer(q,u).ravel())
 assert abs(marginal-(norm(d.sum(0))@q)*(norm(t.mean(0))@u))<1e-12
print(len(err),max(err))
