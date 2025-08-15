"""
Configuration file for DC Motor Simulation
Adjust these parameters to simulate different motor characteristics
"""

class MotorConfig:
    """Configuration class for DC motor parameters"""
    
    # Motor electrical parameters
    ARMATURE_RESISTANCE = 1.0      # Ohm
    ARMATURE_INDUCTANCE = 0.001    # Henry
    TORQUE_CONSTANT = 0.01         # N·m/A
    BACK_EMF_CONSTANT = 0.01       # V·s/rad
    
    # Motor mechanical parameters
    MOMENT_OF_INERTIA = 0.001      # kg·m²
    DAMPING_COEFFICIENT = 0.0001   # N·m·s/rad
    
    # Simulation parameters
    SUPPLY_VOLTAGE = 12.0          # Volts
    SIMULATION_TIME = 2.0          # seconds
    TIME_STEP = 0.001              # seconds
    
    # Visualization parameters
    PLOT_DPI = 100
    ANIMATION_SPEED = 50           # milliseconds between frames

class LoadConfig:
    """Configuration for mechanical load attached to motor"""
    
    # Load parameters (additional to motor inertia)
    LOAD_INERTIA = 0.0005          # kg·m² (additional load)
    LOAD_DAMPING = 0.00005         # N·m·s/rad (additional damping)
    
    # Gear ratio (if applicable)
    GEAR_RATIO = 1.0               # 1:1 direct drive
    
    # Load torque characteristics
    CONSTANT_TORQUE = 0.0          # N·m (constant load torque)
    VISCOUS_FRICTION = 0.0001      # N·m·s/rad (speed-dependent friction)
