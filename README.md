# Fermi-Dirac Distribution Simulator

An interactive GUI application for visualizing the Fermi-Dirac distribution at varying temperatures.

## Features

- Real-time temperature adjustment via slider (1 K to 3000 K)
- Dynamic plotting of the Fermi-Dirac distribution function
- Dark-themed UI with modern styling
- Displays key parameters: Fermi energy, Boltzmann constant, and energy range

## Requirements

- Python 3.x
- tkinter
- matplotlib
- numpy

## Usage

Run the application:

```bash
python main.py
```

Adjust the temperature slider to observe how the Fermi-Dirac distribution changes with temperature.

## Physics

The Fermi-Dirac distribution is given by:

f(E) = 1 / (exp((E - Ef) / (k * T)) + 1)

Where:
- E = Energy (0-10 eV)
- Ef = Fermi energy (5 eV)
- k = Boltzmann constant (8.617e-5 eV/K)
- T = Temperature (K)
