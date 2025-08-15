#!/usr/bin/env python3
"""
Simple demo script for MATLAB DC motor simulation
Standalone version without class for easier testing
"""

import numpy as np
import matplotlib.pyplot as plt

def run_simple_demo():
    """Simple demo that shows DC motor rotation without MATLAB Engine"""
    print("🎯 DC Motor Mechanical Rotation - Simple Demo")
    print("=" * 50)
    
    # DC motor parameters
    V = 12.0      # Voltage (V)
    L = 0.001     # Inductance (H)
    R = 1.0       # Resistance (Ω)
    Kb = 0.01     # Back EMF constant (V·s/rad)
    Kt = 0.01     # Torque constant (N·m/A)
    J = 0.001     # Inertia (kg·m²)
    B = 0.0001    # Damping (N·m·s/rad)
    
    # Simulation parameters
    t_end = 2.0
    dt = 0.01
    t = np.arange(0, t_end, dt)
    
    # Analytical solution for steady-state
    # At steady state: V = R*i + Kb*ω and Kt*i = B*ω
    # Solving gives: ω_ss = (V*Kt)/(R*B + Kb*Kt)
    omega_ss = (V * Kt) / (R * B + Kb * Kt)
    
    # Time constant
    tau = J / (B + (Kt * Kb / R))
    
    # Angular velocity response
    omega = omega_ss * (1 - np.exp(-t / tau))
    
    # Angular position (integral of velocity)
    theta = omega_ss * (t - tau * (1 - np.exp(-t / tau)))
    
    # Current response
    i = (V - Kb * omega) / R
    
    # Display results
    final_angle_deg = np.degrees(theta[-1])
    final_speed = omega[-1]
    
    print(f"📊 DC Motor Mechanical Rotation Results:")
    print(f"   Final rotation angle: {final_angle_deg:.1f} degrees")
    print(f"   Final angular velocity: {final_speed:.2f} rad/s")
    print(f"   Maximum current: {max(i):.2f} A")
    print(f"   Total mechanical rotation: {final_angle_deg:.1f}° in {t_end:.1f} seconds")
    print(f"   Motor shaft completed {final_angle_deg/360:.1f} full rotations")
    
    # Create visualization
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))
    fig.suptitle('DC Motor Mechanical Rotation - MATLAB Equivalent', fontsize=16)
    
    # Angular velocity
    ax1.plot(t, omega, 'b-', linewidth=2)
    ax1.set_xlabel('Time (s)')
    ax1.set_ylabel('Angular Velocity (rad/s)')
    ax1.set_title('Motor Speed Response')
    ax1.grid(True)
    ax1.axhline(y=omega_ss, color='r', linestyle='--', label=f'Steady: {omega_ss:.2f} rad/s')
    ax1.legend()
    
    # Rotation angle
    ax2.plot(t, np.degrees(theta), 'r-', linewidth=2)
    ax2.set_xlabel('Time (s)')
    ax2.set_ylabel('Rotation Angle (degrees)')
    ax2.set_title('Mechanical Rotation')
    ax2.grid(True)
    
    # Current
    ax3.plot(t, i, 'g-', linewidth=2)
    ax3.set_xlabel('Time (s)')
    ax3.set_ylabel('Armature Current (A)')
    ax3.set_title('Motor Current')
    ax3.grid(True)
    
    # Phase portrait
    ax4.plot(np.degrees(theta), omega, 'm-', linewidth=2)
    ax4.set_xlabel('Rotation Angle (degrees)')
    ax4.set_ylabel('Angular Velocity (rad/s)')
    ax4.set_title('Phase Portrait')
    ax4.grid(True)
    
    plt.tight_layout()
    plt.show()
    
    print("✅ DC Motor mechanical rotation demonstration complete!")
    return t, theta, omega, i

if __name__ == "__main__":
    run_simple_demo()
