# Computational Model of Lithium-11: Neutron Skin Analysis

This repository contains a numerical model developed to simulate the exotic structural properties of the **Lithium-11 ($^{11}Li$)** nucleus. Known as the archetype of a two-neutron halo system, $^{11}Li$ features a spatial extent that significantly exceeds standard liquid-drop model predictions.

## Research Context
Developed during a Research Training program at the **Saha Institute of Nuclear Physics (SINP)**, this project models the Borromean structure of $^{11}Li$ by decoupling its density into two distinct components:
* **The Core ($^9Li$):** Modeled using a compact Gaussian (Harmonic Oscillator) density.
* **The Halo ($2n$):** Modeled using a diffuse Woods-Saxon potential to simulate weak binding and quantum tunneling.

## Numerical Methodology
The core engine utilizes a Python-based integration framework to calculate the **Root Mean Square (RMS) radii** of the core and halo distributions:

$$R_{rms}=\sqrt{\frac{\int r^{4}\rho(r)dr}{\int r^{2}\rho(r)dr}}$$

### Key Implementation Details
* **Numerical Integration:** Employs the Trapezoidal rule over a radial grid ($r \in [0, 15]$ fm) to handle arbitrary density shapes.
* **Parameterization:** Specifically tuned for $A=11$ with a potential depth $V_0 = 50$ MeV and radius $r_0 = 1.25$ fm.
* **Normalization:** Ensures particle number conservation by normalizing the total volume integral to the mass number ($A=11$).

## Results and Validation
The simulation successfully reproduces the structural separation characteristic of halo nuclei:
* **RMS Core (Gaussian):** $\approx 2.205$ fm
* **RMS Halo (Woods-Saxon):** $\approx 4.130$ fm
* **Neutron Skin Thickness ($\Delta R_{skin}$):** $\approx 1.926$ fm


These results provide a quantitative basis for understanding the anomalously large reaction cross-sections observed in neutron-rich matter.

## Repository Structure
* `halo_model.py`: Core Python engine for density calculation and numerical integration.
* `Computational_Model_Lithium11.pdf`: Full technical report detailing the theoretical basis and results.

## Dependencies
* Python 3.x
* NumPy
* Matplotlib

---
**Author:** Sashvat Srivastava  
**Mentor:** Prof. Ushasi Datta (SINP)  
**Affiliation:** Saha Institute of Nuclear Physics (SINP)