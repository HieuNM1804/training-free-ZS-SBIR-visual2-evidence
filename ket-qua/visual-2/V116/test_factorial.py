from factorial import effects,measure
import numpy as np
for i,k in enumerate([25,21],1):
 y=np.repeat(np.arange(k),12);n=len(y)
 v=np.tile([75.,65.,15.,5.],(n,1));e=effects(v);out={row[1]:row[2:] for row in measure(i,y,v)}
 for key,truth in dict(direction=-10.,radius=-60.,interaction=0.,direction_minus_radius=50.,half_recovery=25.,direction_minus_full=60.).items():
  assert (e[key]==truth).all()
  np.testing.assert_allclose(out[key],[truth,truth,truth,k if truth>0 else 0,truth,truth])
 v=np.random.default_rng(42).uniform(0,100,(n,4));e=effects(v)
 np.testing.assert_allclose(e['direction']+e['radius'],v[:,3]-v[:,0])
 for row in measure(i,y,v):
  x=e[row[1]];leave=[x[y!=j].mean() for j in range(k)]
  np.testing.assert_allclose(row[-2:],[min(leave),max(leave)])
print('paired contrasts, interaction, and leave-one-class-out checked')
