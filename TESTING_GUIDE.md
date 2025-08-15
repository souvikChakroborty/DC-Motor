# DC Motor Visualization Testing Guide

## Quick Testing Commands

### 1. Ultra-Realistic 3D Motor (Recommended)
```bash
python ultra_realistic_3d_motor.py
```
**What to expect**: A realistic 775 DC motor with proper dimensions, rotating shaft, copper windings, permanent magnets, and cooling vents.

### 2. Realistic 3D Motor
```bash
python dc_motor_mechanical_rotation.py
```
**What to expect**: 3D motor visualization with cross-section views and performance plots.

### 3. Interactive Real-Time Control
```bash
python real_time_motor_rotation.py
```
**What to expect**: Interactive window with sliders to control voltage, load torque, and resistance in real-time.

## Step-by-Step Testing

### Step 1: Basic Functionality Test
1. Open terminal/command prompt
2. Navigate to project directory
3. Run: `python ultra_realistic_3d_motor.py`
4. **Expected**: 3D window opens showing a realistic DC motor
5. **Verify**: Motor rotates with realistic physics

### Step 2: Interactive Testing
1. Run: `python real_time_motor_rotation.py`
2. **Expected**: Window with sliders and buttons
3. **Test controls**:
   - Move voltage slider (0-24V)
   - Click Start/Stop buttons
   - Adjust load torque
   - Click Reset button

### Step 3: Performance Verification
1. Run: `python dc_motor_mechanical_rotation.py`
2. **Expected**: Multiple plots showing:
   - 3D motor rotation
   - Speed vs time
   - Current vs time
   - Power consumption

## Troubleshooting

### If nothing opens:
```bash
# Check Python installation
python --version

# Install required packages
pip install numpy matplotlib scipy

# Test basic functionality
python -c "import matplotlib.pyplot as plt; plt.plot([1,2,3]); plt.show()"
```

### If animations are slow:
- Close other applications
- Reduce animation quality by editing the file
- Use simpler visualization: `python dc_motor_simulation.py`

### Testing on different systems:
- **Windows**: Use Command Prompt or PowerShell
- **Mac/Linux**: Use Terminal
- **IDE**: Run directly from VS Code terminal

## Visual Verification Checklist

✅ **3D Motor appears** with realistic proportions
✅ **Shaft rotates** when simulation runs
✅ **Performance plots** update in real-time
✅ **Interactive controls** respond to input
✅ **Realistic colors** and textures visible
✅ **Motor specifications** displayed correctly

## Quick Test Script
Save this as `quick_test.py`:
```python
import ultra_realistic_3d_motor as ur
motor = ur.UltraRealistic3DDCMotor()
motor.run_realistic_simulation()
```
Then run: `python quick_test.py`
