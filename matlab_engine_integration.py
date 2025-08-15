#!/usr/bin/env python3
"""
MATLAB Engine Integration for DC Motor Simulation
This script uses MATLAB Engine API for Python to control the DC motor simulation
"""

import matlab.engine
import numpy as np
import matplotlib.pyplot as plt
import os

class DCMotorMATLAB:
    """
    Python interface for MATLAB DC motor simulation
    Handles MATLAB engine startup and parameter passing
    """
    
    def __init__(self):
        """Initialize MATLAB engine"""
        print("🚀 Starting MATLAB Engine...")
        try:
            self.eng = matlab.engine.start_matlab()
            print("✅ MATLAB Engine started successfully")
        except Exception as e:
            print(f"❌ Error starting MATLAB Engine: {e}")
            print("💡 Make sure MATLAB is installed and MATLAB Engine API for Python is configured")
            raise
    
    def run_simulation(self, V=12, L=0.001, R=1.0, Kb=0.01, Kt=0.01, J=0.001, B=0.0001, t_end=2.0, dt=0.01):
        """
        Run DC motor simulation in MATLAB
        
        Parameters:
        V - Applied voltage (V)
        L - Armature inductance (H)
        R - Armature resistance (Ω)
        Kb - Back EMF constant (V·s/rad)
        Kt - Torque constant (N·m/A)
        J - Rotor inertia (kg·m²)
        B - Damping coefficient (N·m·s/rad)
        t_end - Simulation end time (s)
        dt - Time step (s)
        
        Returns:
        t - Time vector
        theta - Angular position (rad)
        omega - Angular velocity (rad/s)
        i - Armature current (A)
        """
        
        print(f"🔧 Running MATLAB simulation with parameters:")
        print(f"   Voltage: {V} V")
        print(f"   Inductance: {L} H")
        print(f"   Resistance: {R} Ω")
        print(f"   Back EMF constant: {Kb} V·s/rad")
        print(f"   Torque constant: {Kt} N·m/A")
        print(f"   Inertia: {J} kg·m²")
        print(f"   Damping: {B} N·m·s/rad")
        print(f"   Simulation time: {t_end} s")
        
        # Convert Python parameters to MATLAB doubles
        V_mat = float(V)
        L_mat = float(L)
        R_mat = float(R)
        Kb_mat = float(Kb)
        Kt_mat = float(Kt)
        J_mat = float(J)
        B_mat = float(B)
        t_end_mat = float(t_end)
        dt_mat = float(dt)
        
        # Run MATLAB simulation
        try:
            result = self.eng.dc_motor_matlab(V_mat, L_mat, R_mat, Kb_mat, Kt_mat, J_mat, B_mat, t_end_mat, dt_mat, nargout=4)
            t, theta, omega, i = result
            
            # Convert MATLAB arrays to Python numpy arrays
            t = np.array(t).flatten()
            theta = np.array(theta).flatten()
            omega = np.array(omega).flatten()
            i = np.array(i).flatten()
            
            print("✅ MATLAB simulation completed successfully")
            return t, theta, omega, i
            
        except Exception as e:
            print(f"❌ Error running MATLAB simulation: {e}")
            raise
    
    def plot_results_python(self, t, theta, omega, i):
        """Plot results using Python matplotlib"""
        print("📊 Creating Python plots...")
        
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))
        fig.suptitle('DC Motor Mechanical Rotation - Python Visualization', fontsize=16)
        
        # Angular velocity
        ax1.plot(t, omega, 'b-', linewidth=2)
        ax1.set_xlabel('Time (s)')
        ax1.set_ylabel('Angular Velocity (rad/s)')
        ax1.set_title('Motor Speed Response')
        ax1.grid(True)
        
        # Rotation angle
        theta_deg = np.degrees(theta)
        ax2.plot(t, theta_deg, 'r-', linewidth=2)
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
        ax4.plot(theta_deg, omega, 'm-', linewidth=2)
        ax4.set_xlabel('Rotation Angle (degrees)')
        ax4.set_ylabel('Angular Velocity (rad/s)')
        ax4.set_title('Phase Portrait')
        ax4.grid(True)
        
        plt.tight_layout()
        plt.show()
    
    def close(self):
        """Close MATLAB engine"""
        if hasattr(self, 'eng'):
            self.eng.quit()
            print("✅ MATLAB Engine closed")

def demo_matlab_integration():
    """Demonstrate MATLAB-Python integration"""
    print("🎬 Starting MATLAB-Python DC Motor Demo...")
    
    try:
        # Initialize MATLAB interface
        motor_sim = DCMotorMATLAB()
        
        # Run simulation with sample parameters
        t, theta, omega, i = motor_sim.run_simulation(
            V=12,      # 12V supply
            L=0.001,   # 1 mH
            R=1.0,     # 1 Ω
            Kb=0.01,   # Back EMF constant
            Kt=0.01,   # Torque constant
            J=0.001,   # Rotor inertia
            B=0.0001,  # Damping
            t_end=2.0, # 2 seconds
            dt=0.01    # 10ms time step
        )
        
        # Display results
        final_angle_deg = np.degrees(theta[-1])
        final_speed = omega[-1]
        
        print(f"\n📈 Results Summary:")
        print(f"   Total mechanical rotation: {final_angle_deg:.1f} degrees")
        print(f"   Full rotations: {final_angle_deg/360:.1f}")
        print(f"   Final angular velocity: {final_speed:.2f} rad/s")
        print(f"   Maximum current: {max(i):.2f} A")
        
        # Plot results in Python
        motor_sim.plot_results_python(t, theta, omega, i)
        
        # Close MATLAB engine
        motor_sim.close()
        
    except Exception as e:
        print(f"❌ Demo failed: {e}")
        print("💡 Make sure MATLAB Engine API is properly installed")

if __name__ == "__main__":
    demo_matlab_integration()
