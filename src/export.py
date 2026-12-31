"""this exports the build to a useable html"""
import json,base64
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicHermiteSpline

root=Path(__file__).resolve().parent

def export(sol,AU,filename='GiosAwesomeNewYear.html'):
    if not sol.success or len(sol.y)!=4: raise ValueError('Use a complete [x,y,vx,vy] solution.')
    xy=CubicHermiteSpline(sol.t,sol.y[:2].T/AU,sol.y[2:].T/AU)(np.linspace(sol.t[0],sol.t[-1],2049))
    if np.linalg.norm(xy[-1]-xy[0])>.001: raise ValueError('Supply one closed orbit.')
    html=(root/'scene.html').read_text(encoding='utf8')
    html=html.replace('IVP_DATA',json.dumps(xy.round(9).tolist())).replace('CITY_DATA',(root/'cities.json').read_text().replace('<','\\u003c'))
    for name in ['sun','earth_daymap','earth_nightmap','earth_clouds','stars_milky_way']:
        data=base64.b64encode((root/'assets'/(name+'.jpg')).read_bytes()).decode()
        html=html.replace('@'+name+'@','data:image/jpeg;base64,'+data)
    Path(filename).write_text(html,encoding='utf8')
    return Path(filename).resolve()
