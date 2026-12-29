import numpy as np,torch as t
from pathlib import Path
s=(Path(__file__).resolve().parents[3]/'.method-worktrees/visual2-full-consensus/visual2/image/run.py').read_text()
exec(s[s.index('def bounds'):s.index('rec=defaultdict')]);t.manual_seed(42);t.set_num_threads(2)
for n,k in [(12,4),(701,83),(17100,684),(12552,620)]:
 for x in [t.rand(25,n),t.randint(0,6,(25,n)).float()]:
  a,b=np.split(np.random.default_rng(42).permutation(n),[k]);np.testing.assert_array_equal(bounds(x.numpy(),a,b),accelerated(x,a,b,'cpu'))
print('all 8 checks passed')
