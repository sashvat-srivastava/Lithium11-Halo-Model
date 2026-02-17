import numpy as np
import matplotlib.pyplot as plt

exp = np.exp
pi = np.pi
abs = np.abs
sqrt = np.sqrt
integrate = np.trapezoid

V0 = 50 
r0 = 1.25 
A_target = 11

def Radius(A):
    R = r0 * A**(1/3)
    return R

def WoodsSaxon(A, a, r):
    V = -V0/(1+exp((r - Radius(A))/a))
    return V

def Gaussian_HO(r, b=1.8):
    return exp(-(r**2)/(b**2))

def calc_rms(r_grid, rho_values):
    integrand_num = 4 * pi * (r_grid**4) * rho_values
    integral_num = integrate(integrand_num, r_grid)
    
    integrand_den = 4 * pi * (r_grid**2) * rho_values
    integral_den = integrate(integrand_den, r_grid)
    
    return sqrt(integral_num / integral_den)

rs = np.linspace(0,15,200)

Vs_core = WoodsSaxon(A_target, 0.65, rs)
Vs_halo = WoodsSaxon(A_target, 0.95, rs)

int_halo= 4*pi*rs**2*abs(Vs_halo)
pot_vol_halo = integrate(int_halo, rs)
C_halo = A_target/pot_vol_halo
rho_halo = C_halo * abs(Vs_halo)

rho_gauss = Gaussian_HO(rs)
int_gauss = 4*pi*rs**2*rho_gauss
vol_gauss = integrate(int_gauss, rs)
C_gauss = A_target/vol_gauss
rho_gauss = C_gauss * rho_gauss

rms_core = calc_rms(rs, rho_gauss)
rms_halo = calc_rms(rs, rho_halo)
skin_thickness = rms_halo - rms_core

print(f"RMS Core (Gaussian): {rms_core:.3f} fm")
print(f"RMS Halo (WS): {rms_halo:.3f} fm")
print(f"Neutron Skin Thickness: {skin_thickness:.3f} fm")

def plot_potential():
    plt.plot(rs, Vs_core, label = 'Core Potential')
    plt.plot(rs, Vs_halo, label = 'Halo Potential')
    plt.xlabel("r (fm)")
    plt.ylabel("V(r) [MeV]")
    plt.title(f"Woods-Saxon Potential for A={A_target}")

def plot_density():
    plt.plot(rs, rho_gauss, label = 'Core (Gaussian)', color='green')
    plt.plot(rs, rho_halo, label = 'Halo (WS)', color='orange')
    plt.axvspan(rms_core, rms_halo, color='red', alpha=0.1, label='Skin Region')
    plt.xlabel('r (fm)')
    plt.ylabel('Rho(r) (nucleons/fm^3)')
    plt.title(f'Matter Density & Neutron Skin for A = {A_target}')

plot_density()
#plot_potential()

plt.grid()
plt.legend()
plt.show()