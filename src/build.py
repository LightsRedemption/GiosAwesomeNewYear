import numpy as np
from scipy.integrate import solve_ivp
from export_orbit import export

AU=1.495978707e11
mu=6.6743e-11*1.989e30
e=.0167
rp=AU*(1-e)
vp=np.sqrt(mu*(2/rp-1/AU))
T=2*np.pi*np.sqrt(AU**3/mu)

def rhs(t,state):
    x,y,vx,vy=state
    k=-mu/np.hypot(x,y)**3
    return vx,vy,k*x,k*y
  
sol=solve_ivp(rhs,(0,T),[rp,0,0,vp],method='DOP853',
              t_eval=np.linspace(0,T,1001),rtol=1e-12,atol=1e-9)

print(export(sol,AU))
