import numpy as np
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1,-1])
psi=np.array([np.sqrt(3)/2,1j/2]);rho=np.outer(psi,psi.conj())
r=np.array([np.trace(rho@a).real for a in (X,Y,Z)])
assert np.isclose(np.linalg.norm(r),1)
print('Bloch vector',r)
for p in (0,.5,1):
    vals=np.linalg.eigvalsh((np.eye(2)+p*Z)/2); vals=vals[vals>0]; print(p,-sum(vals*np.log2(vals)))
