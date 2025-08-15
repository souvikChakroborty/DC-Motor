# MATLAB-Python DC Motor Simulation - Installation & Setup Guide

## 🎯 Overview
This project provides a complete MATLAB-Python integrated DC motor simulation that demonstrates mechanical rotation of a DC motor driving a mechanical object.

## 📋 System Requirements

### Required Software:
- **MATLAB** (R2016b or later)
- **Python** (3.7 or later)
- **MATLAB Engine API for Python**

## 🔧 Installation Steps

### 1. Install MATLAB Engine API for Python

#### Windows:
```bash
# Navigate to MATLAB engine directory
cd "C:\Program Files\MATLAB\R20XXx\extern\engines\python"

# Install MATLAB Engine
python setup.py install
```

#### macOS/Linux:
```bash
# Navigate to MATLAB engine directory
cd /Applications/MATLAB_R20XXx.app/extern/engines/python

# Install MATLAB Engine
python setup.py install
```

### 2. Verify Installation
```bash
python -c "import matlab.engine; print('MATLAB Engine installed successfully')"
```

### 3. Install Python Dependencies
```bash
pip install numpy matplotlib
```

## 🚀 Quick Start Guide

### Method 1: Run MATLAB Script Directly
```bash
# In MATLAB Command Window:
cd 'path/to/project'
dc_motor_matlab
```

### Method 2: Python-MATLAB Integration
```bash
# Run Python integration script
python matlab_engine_integration.py
```

### Method 3: Simple Demo (No MATLAB Engine)
```bash
# Run standalone demo
python run_matlab_demo.py
```

## 📁 Project Structure

```
dc-motor-matlab-python/
├── dc_motor_matlab.m          # Main MATLAB simulation
├── matlab_engine_integration.py  # Python-MATLAB integration
├── run_matlab_demo.py         # Standalone demo
├── INSTALL_INSTRUCTIONS.md    # This file
└── requirements.txt          # Python dependencies
```

## 🔍 Testing the Installation

### Test 1: MATLAB Script
```matlab
% In MATLAB:
V = 12; L = 0.001; R = 1; Kb = 0.01; Kt = 0.01; J = 0.001; B = 0.0001;
[t, theta, omega, i] = dc_motor_matlab(V, L, R, Kb, Kt, J, B, 2.0, 0.01);
```

### Test 2: Python Integration
```python
from matlab_engine_integration import DCMotorMATLAB
motor = DCMotorMATLAB()
t, theta, omega, i = motor.run_simulation()
motor.plot_results_python(t, theta, omega, i)
```

## ⚠️ Troubleshooting

### Common Issues:

#### 1. MATLAB Engine Not Found
**Error:** `ModuleNotFoundError: No module named 'matlab'`
**Solution:** 
- Ensure MATLAB is installed
- Run MATLAB Engine setup as administrator
- Check Python path includes MATLAB Engine

#### 2. MATLAB Not in PATH
**Error:** `matlab.engine.EngineError: MATLAB process terminated unexpectedly`
**Solution:**
- Add MATLAB to system PATH
- Restart terminal/IDE after MATLAB installation

#### 3. Permission Issues (Windows)
**Solution:**
- Run Command Prompt as Administrator
- Use: `python -m pip install --user matlabengine`

#### 4. MATLAB Version Compatibility
**Solution:**
- Ensure MATLAB version supports Engine API (R2016b+)
- Check MATLAB documentation for your version

## 🎬 Usage Examples

### Basic Usage:
```python
# Simple parameter set
motor = DCMotorMATLAB()
t, theta, omega, i = motor.run_simulation(V=12, t_end=3.0)
```

### Advanced Usage:
```python
# Custom motor parameters
params = {
    'V': 24,      # 24V supply
    'L': 0.002,   # 2 mH
    'R': 0.5,     # 0.5 Ω
    'Kb': 0.02,   # Back EMF constant
    'Kt': 0.02,   # Torque constant
    'J': 0.002,   # Higher inertia
    'B': 0.0002,  # More damping
    't_end': 5.0  # Longer simulation
}

t, theta, omega, i = motor.run_simulation(**params)
```

## 📊 Understanding the Results

### Key Outputs:
- **theta**: Angular position (rad) - mechanical rotation
- **omega**: Angular velocity (rad/s) - motor speed
- **i**: Armature current (A) - electrical input
- **t**: Time vector (s)

### Mechanical Rotation:
- **720 degrees** = 2 full rotations
- **360 degrees** = 1 full rotation
- **Final angle** shows total mechanical rotation

## 🔧 VS Code Setup

### 1. Install Extensions:
- Python extension
- MATLAB extension (optional)

### 2. Configure Python Interpreter:
- Press `Ctrl+Shift+P`
- Select "Python: Select Interpreter"
- Choose your Python installation

### 3. Set MATLAB Path (if needed):
```json
// In VS Code settings.json
{
    "python.defaultInterpreterPath": "path/to/python",
    "matlab.matlabpath": "path/to/matlab"
}
```

## 🎮 Interactive Mode

### Run in MATLAB:
```matlab
% Interactive parameter adjustment
V = input('Enter voltage (V): ');
J = input('Enter rotor inertia (kg·m²): ');
[t, theta, omega, i] = dc_motor_matlab(V, 0.001, 1, 0.01, 0.01, J, 0.0001, 2.0, 0.01);
```

## 📈 Performance Tips

### For Faster Simulations:
- Increase time step (dt)
- Reduce simulation time (t_end)
- Use analytical solutions for simple cases

### For Accuracy:
- Decrease time step
- Use ode45 solver (default)
- Verify steady-state values

## 🆘 Getting Help

### MATLAB Documentation:
- Type `doc matlab.engine` in MATLAB
- Visit: https://www.mathworks.com/help/matlab/call-matlab-from-python.html

### Python Resources:
- NumPy documentation
- Matplotlib tutorials

## ✅ Verification Checklist

- [ ] MATLAB installed and licensed
- [ ] MATLAB Engine API installed
- [ ] Python dependencies installed
- [ ] MATLAB script runs without errors
- [ ] Python integration works
- [ ] Plots display correctly
- [ ] Animation shows motor rotation

## 🎯 Next Steps

1. **Run the demo:** `python run_matlab_demo.py`
2. **Try different parameters** in the MATLAB script
3. **Experiment with Python integration**
4. **Create custom motor models**
5. **Add control systems** (PID, etc.)

Your DC motor simulation is now ready to demonstrate mechanical rotation with full MATLAB-Python integration!
