import numpy as np
import matplotlib.pyplot as plt
import streamlit as st
import pandas as pd
st.title("NACA Airfoil Generator")

t_c = st.sidebar.slider("Thickness-to-Chord Ratio (t/c)", 0.01, 0.5, 0.12, 0.01)
m_c = st.sidebar.slider("Maximum Camber-to-Chord Ratio (m/c)", 0.0, 0.09, 0.04, 0.01)
p_c = st.sidebar.slider("Position of Maximum Camber (p/c)", 0.0, 0.9, 0.4, 0.1)
c = st.sidebar.slider("Chord Length (c)", 0.1, 10.0, 1.0, 0.1)
n_points = st.sidebar.slider("Number of Points", 10, 1000, 500, 10)
# Generate x coordinates
x = np.linspace(0, c, n_points)

# Calculate normalized thickness distribution
y_t = (5 * t_c) * (0.2969 * np.sqrt(x/c) - 0.1260 * (x/c) - 0.3516 * (x/c)**2 + 0.2843 * (x/c)**3 - 0.1015 * (x/c)**4)

# Calculate camber line coordinates and slope
y_camber = np.zeros_like(x)
dy_camber_dx = np.zeros_like(x)
if p_c != 0:
    for i in range(len(x)):
        if x[i] <= p_c * c:
            y_camber[i] = (m_c / (p_c**2)) * (2 * p_c * (x[i]/c) - (x[i]/c)**2)
            dy_camber_dx[i] = (m_c / (p_c**2)) * (2 * p_c - 2 * x[i] / c)
        else:
            y_camber[i] = (m_c / ((1-p_c)**2)) * ((1-2*p_c) + 2*p_c*(x[i]/c) - (x[i]/c)**2)
            dy_camber_dx[i] = (m_c / ((1-p_c)**2)) * (2*p_c - 2*x[i]/c)

# Calculate slope angle
theta = np.arctan(dy_camber_dx)

# Calculate upper and lower surface coordinates
x_upper = x/c - y_t * np.sin(theta)
y_upper = y_camber + y_t * np.cos(theta)
x_lower = x/c + y_t * np.sin(theta)
y_lower = y_camber - y_t * np.cos(theta)

# Plotting the airfoil
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(x_upper*c, y_upper*c, label='Upper Surface', color='blue')
ax.plot(x_lower*c, y_lower*c, label='Lower Surface', color='red')
ax.plot(x, y_camber*c, label='Camber Line', color='green')
ax.axhline(0, color='black', lw=0.5, ls='--')  # x-axis
ax.axvline(0, color='black', lw=0.5, ls='--')  # y-axis
ax.set_title(f'NACA {int(m_c*100)}{int(p_c*10)}{int(t_c*100)} Airfoil')
ax.set_xlabel('Chord Position (x)')
ax.set_ylabel('Thickness (y)')
ax.set_xlim(0, c)
ax.set_ylim(-0.1, 0.1)  # Adjust y-limits for better visibility
ax.grid()
ax.legend()
ax.axis('equal')  # Equal aspect ratio

# Show the plot in Streamlit
st.pyplot(fig)