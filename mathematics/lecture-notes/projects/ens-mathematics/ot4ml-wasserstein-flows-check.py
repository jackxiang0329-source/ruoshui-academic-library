"""CPU fixture: forward/backward, central differences, p=2 and p>2."""
import json, numpy as np
def q(x,y,p,eps):
    def power(a,b): return (np.sum((a[:,None]-b[None,:])**2,axis=-1)+eps)**(p/2)
    return 2*power(x,y).mean()-power(x,x).mean()-power(y,y).mean()
def g(x,y,p,eps):
    def kernel(a,b):
        z=a[:,None]-b[None,:]
        return -p*z*(np.sum(z*z,axis=-1,keepdims=True)+eps)**(p/2-1)
    return 2/len(x)*(kernel(x,x).mean(axis=1)-kernel(x,y).mean(axis=1))
def fixture():
    rng=np.random.default_rng(134);x=rng.normal(size=(7,2));y=rng.normal(size=(5,2))
    h=1e-5; fd=np.zeros_like(x)
    for ij in np.ndindex(x.shape):
        e=np.zeros_like(x);e[ij]=h;fd[ij]=(q(x+e,y,1,1e-8)-q(x-e,y,1,1e-8))/(2*h)
    err=float(abs(fd-g(x,y,1,1e-8)).max())
    mean_err=abs(q(x,y,2,0)-2*np.sum((x.mean(0)-y.mean(0))**2))
    neg=q(np.array([[-1.],[1.]]), np.zeros((1,1)),3,0)
    assert err<1e-8 and mean_err<1e-12 and neg==-2
    return {'finite_difference_coordinates':int(x.size),'gradient_max_error':err,'p2_mean_identity_error':float(mean_err),'p3_counterexample':float(neg)}
if __name__=='__main__':print(json.dumps(fixture()))
