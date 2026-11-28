"""Independent Unit I computational checks. Python 3 + NumPy; matplotlib optional."""
import numpy as np
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1,-1]).astype(complex)
P=(X,Y,Z)
def density(v):
    assert np.isclose(np.vdot(v,v),1)
    return np.outer(v,v.conj())
def bloch(rho):
    return np.array([np.trace(rho@p).real for p in P])
def entropy(rho):
    e=np.linalg.eigvalsh(rho)
    assert e.min()>=-1e-12 and np.isclose(e.sum(),1)
    e=e[e>1e-15]
    return -np.sum(e*np.log2(e))
def trace_distance(a,b):
    return np.abs(np.linalg.eigvalsh(a-b)).sum()/2
zero=np.array([1,0],complex); plus=np.array([1,1],complex)/np.sqrt(2)
a=density(zero); b=density(plus)
for theta in np.linspace(0,np.pi,21):
    for phi in np.linspace(0,2*np.pi,31):
        v=np.array([np.cos(theta/2),np.exp(1j*phi)*np.sin(theta/2)])
        r=bloch(density(v))
        np.testing.assert_allclose(r,[np.sin(theta)*np.cos(phi),np.sin(theta)*np.sin(phi),np.cos(theta)],atol=1e-12)
for eta in np.linspace(0,1,11):
    m=np.diag(np.sqrt([(1+eta)/2,(1-eta)/2]))
    n=np.diag(np.sqrt([(1-eta)/2,(1+eta)/2]))
    out=m@b@m+n@b@n
    np.testing.assert_allclose(bloch(out),[np.sqrt(1-eta**2),0,0],atol=1e-12)
    assert np.isclose(np.trace(out@out).real,1-eta**2/2)
for gamma in np.linspace(0,np.pi,21):
    v=np.array([np.cos(gamma/2),np.sin(gamma/2)])
    assert np.isclose(trace_distance(a,density(v)),np.sin(gamma/2))
print("Mixture entropy:",entropy(.6*a+.4*b))
print("Helstrom success:",(1+trace_distance(a,b))/2)
print("PASS: Bloch, unsharp measurement, trace distance checks")
