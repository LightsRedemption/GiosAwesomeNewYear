# 🌎 Gio's Awesome New Year!

### An Interactive Earth–Sun Orbital Simulation

[![Launch Simulation](https://img.shields.io/badge/Launch-Interactive_Simulation-blue?style=for-the-badge)](https://lightsredemption.github.io/GiosAwesomeNewYear/)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?style=for-the-badge&logo=scipy&logoColor=white)

## 🚀 [Launch the Live Simulation](https://lightsredemption.github.io/GiosAwesomeNewYear/)

## About This Project

Every year, billions of people celebrate the arrival of the New Year. However, we often forget what we are celebrating from an astronomical perspective.

Throughout the year, Earth travels approximately 940 million kilometers around the Sun at an average orbital velocity of nearly 30 km/s. Regardless of where we live, who we are, or what challenges we face, we are all passengers on the same planet, completing this incredible journey together.

I created this project as a fun way to combine my background in computational physics and astrophysics with the celebration of the New Year.

I hope this serves as a reminder to us all that one of the longest and toughest journeys we ever complete is our journey around the Sun **TOGETHER!**

Happy New Year!

— Giovanny Rosales

---

## ✨ Features

- Numerically integrated Earth–Sun orbital dynamics
- Real-time astronomical position estimation
- Interactive location-dependent New Year's countdown
- More than 28,000 supported US locations
- Dynamic solar illumination
- Spherical texture mapping
- Earth's daytime and nighttime surface textures
- Atmospheric glow and animated solar corona
- Inclined orbital viewing perspective
- Accelerated orbital playback
- Animated orbital trajectory
- Midnight fireworks and New Year's celebration
- Full-screen viewing
- Offline functionality through a standalone HTML file

---

## 🎮 Simulation Modes

| Mode | Description |
|------|-------------|
| **Live** | Estimates Earth's current heliocentric position and synchronizes the countdown with the selected city's local time. |
| **Replay Orbit** | Replays a numerically integrated orbital revolution with accelerated time and a slowdown approaching midnight. |
| **Test Midnight** | Simulates the final ten seconds of the year and previews the New Year's celebration. |
| **Full Screen** | Expands the visualization for an immersive experience. |

---

## 📐 Physics and Mathematical Framework

### 1. Newtonian Gravitation

The numerical simulation begins with Newton's law of universal gravitation.

$$
\vec{F}=-\frac{GMm}{r^3}\vec{r}
$$

Applying Newton's second law yields the gravitational equation of motion.

$$
\frac{d^2\vec{r}}{dt^2}
=-\frac{GM}{r^3}\vec{r}
$$

Where:

- $G$ is the gravitational constant.
- $M$ is the mass of the Sun.
- $m$ is the mass of Earth.
- $\vec{r}$ is Earth's heliocentric position vector.
- $r$ is the magnitude of the position vector.

Assuming a two-dimensional orbital plane, the equations of motion become

$$
\ddot{x}=-\frac{GMx}{(x^2+y^2)^{3/2}}
$$

$$
\ddot{y}=-\frac{GMy}{(x^2+y^2)^{3/2}}
$$

### 2. Initial Conditions

Earth's orbit is modeled as an ellipse with the Sun located at one focus.

| Physical Parameter | Adopted Value |
|------|------|
| Gravitational constant | $6.6743 \times 10^{-11}$ m³ kg⁻¹ s⁻² |
| Solar mass | $1.989 \times 10^{30}$ kg |
| Astronomical unit | $1.495978707 \times 10^{11}$ m |
| Semi-major axis | 1 AU |
| Orbital eccentricity | 0.0167 |

The perihelion and aphelion distances are calculated using

$$
r_p=a(1-e)
$$

$$
r_a=a(1+e)
$$

The initial orbital velocity is determined using the vis-viva equation.

$$
v=\sqrt{GM\left(\frac{2}{r}-\frac{1}{a}\right)}
$$

The numerical integration begins at perihelion with an initial state vector of

$$
\mathbf{S}_0=
\begin{bmatrix}
r_p\\
0\\
0\\
v_p
\end{bmatrix}
$$

### 3. Orbital Period

The theoretical orbital period is calculated using Kepler's third law.

$$
T=2\pi\sqrt{\frac{a^3}{GM}}
$$

### 4. Numerical Integration

The second-order differential equations are transformed into a system of four coupled first-order ordinary differential equations.

$$
\frac{d}{dt}
\begin{bmatrix}
x\\
y\\
v_x\\
v_y
\end{bmatrix}
=
\begin{bmatrix}
v_x\\
v_y\\
-\frac{GMx}{r^3}\\
-\frac{GMy}{r^3}
\end{bmatrix}
$$

The system is numerically integrated using SciPy's `solve_ivp` with the DOP853 eighth-order explicit Runge–Kutta algorithm.

```python
def equations_of_motion(t, state):

    x, y, vx, vy = state

    r = np.sqrt(x**2 + y**2)

    ax = -G*M_sun*x/r**3
    ay = -G*M_sun*y/r**3

    return [vx, vy, ax, ay]
```

```python
sol = solve_ivp(
    equations_of_motion,
    (0, T),
    state0,
    method="DOP853",
    t_eval=np.linspace(0, T, 1001),
    rtol=1e-12,
    atol=1e-9
)
```

Cubic Hermite interpolation is subsequently used to generate a smooth trajectory from the numerical position and velocity solutions for visualization.

---

## 📊 Numerical Validation

The numerical integration was evaluated using fundamental conservation laws and analytical orbital relationships.

### Conservation of Energy

The specific orbital energy of the system is given by

$$
\epsilon=\frac{v^2}{2}-\frac{GM}{r}
$$

For a conservative two-body system, this quantity should remain constant throughout the orbit.

### Conservation of Angular Momentum

The specific angular momentum is calculated using

$$
\vec{h}=\vec{r}\times\vec{v}
$$

For the two-dimensional simulation,

$$
h_z=xv_y-yv_x
$$

### Orbital Closure Error

The positional difference between the initial and final states after one theoretical orbital period is calculated using

$$
\Delta r=\sqrt{(x_f-x_0)^2+(y_f-y_0)^2}
$$

During the initial circular-orbit validation, the numerical integration produced an orbital closure error of approximately **0.2912 meters** over a complete revolution.

### Expected Elliptical Orbital Parameters

| Parameter | Approximate Value |
|------|------|
| Perihelion distance | 0.9833 AU |
| Aphelion distance | 1.0167 AU |
| Maximum orbital velocity | 30.29 km/s |
| Minimum orbital velocity | 29.30 km/s |
| Orbital period | 365.2 days |
| Orbital eccentricity | 0.0167 |

---

## 🛰️ Real-Time Orbital Estimation

The live simulation uses approximate orbital elements published by NASA's Jet Propulsion Laboratory (JPL) for the Earth–Moon barycenter.

The orbital position is estimated by calculating the time-dependent orbital elements and solving Kepler's equation.

$$
M=E-e\sin E
$$

Where:

- $M$ is the mean anomaly.
- $E$ is the eccentric anomaly.
- $e$ is the orbital eccentricity.

Kepler's equation is solved iteratively using the Newton–Raphson method.

$$
E_{n+1}=E_n-\frac{E_n-e\sin E_n-M}{1-e\cos E_n}
$$

The resulting eccentric anomaly is used to calculate the planar orbital coordinates.

$$
x=a(\cos E-e)
$$

$$
y=a\sqrt{1-e^2}\sin E
$$

The simulation then projects these coordinates onto the viewing plane and synchronizes the New Year's countdown with the selected location's time zone.

---

## 🎨 Computer Graphics and Visualization

### Spherical Texture Mapping

Planetary textures are projected onto a unit sphere defined by

$$
x^2+y^2+z^2=1
$$

The visible hemisphere is calculated using

$$
z=\sqrt{1-x^2-y^2}
$$

Surface coordinates are converted into longitude and latitude to sample equirectangular planetary textures.

$$
\lambda=\operatorname{atan2}(x,z)
$$

$$
\phi=\arcsin(y)
$$

### Solar Illumination

The illumination model uses the dot product between the local surface normal and the direction toward the Sun, inspired by Lambert's cosine law.

$$
I\propto\max(0,\hat{n}\cdot\hat{s})
$$

Daytime and nighttime textures are blended across the solar terminator to produce dynamic illumination.

Additional visual effects include:

- Atmospheric limb brightening
- Solar corona rendering
- Radial brightness gradients
- Orbital trail opacity gradients
- Particle-based fireworks
- Time-dependent texture rotation

---

## 💻 Technologies Used

| Technology | Application |
|------|------|
| Python | Scientific computing and simulation development |
| NumPy | Vectorized mathematical operations |
| SciPy | Numerical integration and interpolation |
| Matplotlib | Scientific visualization and prototyping |
| Pillow | Texture and image processing |
| Jupyter Notebook | Interactive development and numerical analysis |
| JavaScript | Real-time calculations and animation |
| HTML5 Canvas | Graphics rendering |
| CSS | User interface and responsive design |
| GitHub Pages | Website deployment |

---

## 🔬 Development Process

The project was developed in several stages:

1. Derivation of Newtonian equations of motion.
2. Analytical calculation of circular orbital parameters.
3. Numerical integration of the initial value problem.
4. Validation of conservation laws and orbital closure.
5. Introduction of elliptical orbital dynamics.
6. Development of a Matplotlib animation prototype.
7. Implementation of spherical texture mapping.
8. Development of dynamic solar illumination.
9. Integration of numerical trajectory data into an interactive browser visualization.
10. Implementation of real-time orbital estimation and location-dependent countdown functionality.
11. Deployment through GitHub Pages.

---

## ⚠️ Model Assumptions and Limitations

This project is intended for educational, scientific visualization, and entertainment purposes.

- The numerical orbital model assumes a stationary Sun.
- Gravitational perturbations from other celestial bodies are neglected in the two-body integration.
- General relativistic corrections are omitted.
- Planetary radii are exaggerated for visual clarity.
- Earth's rotational speed is adjusted during accelerated playback.
- Atmospheric scattering and solar emission are visually approximated.
- The live orbital model uses approximate astronomical elements rather than high-precision ephemerides.
- A calendar year and an orbital revolution have slightly different durations.
- The New Year's celebration is synchronized with local civil time.

---

## 🔭 Future Improvements

- [ ] Earth–Moon gravitational interactions
- [ ] N-body gravitational simulations
- [ ] Interactive camera inclination
- [ ] Earth's axial tilt and seasonal illumination
- [ ] Interactive orbital parameter controls
- [ ] Real-time velocity and acceleration displays
- [ ] Conservation of energy and angular momentum diagnostics
- [ ] Comparison against JPL Horizons ephemerides
- [ ] Three-dimensional WebGL rendering
- [ ] International location support

---

## 📚 References and Acknowledgments

### Scientific Resources

- [NASA Jet Propulsion Laboratory — Approximate Positions of the Planets](https://ssd.jpl.nasa.gov/planets/approx_pos.html)
- [NASA JPL Horizons System](https://ssd.jpl.nasa.gov/horizons/)
- [SciPy Numerical Integration Documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html)
- [NumPy Documentation](https://numpy.org/doc/)

### Textures and Geographic Data

- [Solar System Scope](https://www.solarsystemscope.com/textures/) — Planetary textures and Milky Way imagery.
- [GeoNames](https://www.geonames.org/) — Geographic location and time zone data.
- [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)

Planetary textures were adapted through spherical projection, rotation, illumination, and compositing. Geographic data was filtered for location selection.

### Development Acknowledgments

AI-assisted development was used for portions of the interactive frontend, graphics implementation, deployment preparation, and technical documentation.

---

## 👨‍🚀 Author

**Giovanny Rosales**

M.S. Computational Physics | B.S. Physics, Specialization in Astrophysics

Research interests include computational astrophysics, orbital mechanics, numerical simulations, stellar astrophysics, machine learning, and scientific computing.

- [Personal Website](https://lightsredemption.github.io/giovannyrosales/)
- [GitHub](https://github.com/LightsRedemption)

---

> Another year, another 940 million kilometers traveled together. 🌎

**Happy New Year!**
