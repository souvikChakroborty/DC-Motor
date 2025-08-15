"""
DC Motor Simulation Model
Simulates the rotation of a mechanical object driven by a DC motor
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint
import matplotlib.animation as animation

class DCMotorSimulation:
    """
    DC Motor Simulation Class
    Models the electrical and mechanical dynamics of a DC motor
    """
    
    def __init__(self):
        # Motor parameters (typical values for a small DC motor)
        self.Ra = 1.0      # Armature resistance (Ohm)
        self.La = 0.001    # Armature inductance (H)
        self.Kt = 0.01     # Torque constant (N·m/A)
        self.Ke = 0.01     # Back EMF constant (V·s/rad)
        self.J = 0.001     # Moment of inertia (kg·m²)
        self.B = 0.0001    # Damping coefficient (N·m·s/rad)
        
        # Simulation parameters
        self.Va = 12.0     # Applied voltage (V)
        self.t_start = 0
        self.t_end = 2.0
        self.dt = 0.001
        
    def motor_dynamics(self, state, t):
        """
        DC motor state-space equations
        state = [theta, omega, ia]
        theta: angular position (rad)
        omega: angular velocity (rad/s)
        ia: armature current (A)
        """
        theta, omega, ia = state
        
        # Electrical equation: Va = Ra*ia + La*dia/dt + Ke*omega
        dia_dt = (self.Va - self.Ra * ia - self.Ke * omega) / self.La
        
        # Mechanical equation: J*domega/dt = Kt*ia - B*omega
        domega_dt = (self.Kt * ia - self.B * omega) / self.J
        
        # Angular velocity is derivative of position
        dtheta_dt = omega
        
        return [dtheta_dt, domega_dt, dia_dt]
    
    def simulate(self):
        """Run the simulation"""
        t = np.arange(self.t_start, self.t_end, self.dt)
        
        # Initial conditions: [theta0, omega0, ia0]
        initial_state = [0, 0, 0]
        
        # Solve ODE
        solution = odeint(self.motor_dynamics, initial_state, t)
        
        theta = solution[:, 0]
        omega = solution[:, 1]
        ia = solution[:, 2]
        
        return t, theta, omega, ia
    
    def plot_results(self, t, theta, omega, ia):
        """Plot simulation results"""
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(12, 10))
        
        # Angular position
        ax1.plot(t, np.degrees(theta), 'b-', linewidth=2)
        ax1.set_xlabel('Time (s)')
        ax1.set_ylabel('Angular Position (degrees)')
        ax1.set_title('Motor Shaft Rotation')
        ax1.grid(True)
        
        # Angular velocity
        ax2.plot(t, omega, 'r-', linewidth=2)
        ax2.set_xlabel('Time (s)')
        ax2.set_ylabel('Angular Velocity (rad/s)')
        ax2.set_title('Motor Speed')
        ax2.grid(True)
        
        # Armature current
        ax3.plot(t, ia, 'g-', linewidth=2)
        ax3.set_xlabel('Time (s)')
        ax3.set_ylabel('Armature Current (A)')
        ax3.set_title('Motor Current')
        ax3.grid(True)
        
        # Phase plot: position vs velocity
        ax4.plot(np.degrees(theta), omega, 'm-', linewidth=2)
        ax4.set_xlabel('Angular Position (degrees)')
        ax4.set_ylabel('Angular Velocity (rad/s)')
        ax4.set_title('Phase Portrait')
        ax4.grid(True)
        
        plt.tight_layout()
        plt.show()
    
    def animate_rotation(self, t, theta):
        """Create animation of rotating object"""
        fig, ax = plt.subplots(figsize=(8, 8))
        
        # Create a simple mechanical object (rectangle)
        rect = plt.Rectangle((-0.5, -0.1), 1, 0.2, fill=True, color='blue')
        ax.add_patch(rect)
        
        # Set up the plot
        ax.set_xlim(-2, 2)
        ax.set_ylim(-2, 2)
        ax.set_aspect('equal')
        ax.grid(True)
        ax.set_title('DC Motor Driven Mechanical Object Rotation')
        
        # Add center point
        ax.plot(0, 0, 'ro', markersize=8)
        
        def animate(frame):
            angle = theta[frame]
            rect.set_angle(np.degrees(angle))
            return rect,
        
        anim = animation.FuncAnimation(fig, animate, frames=len(t), 
                                     interval=50, blit=True, repeat=True)
        
        plt.show()
        return anim

def run_simulation():
    """Main function to run the DC motor simulation"""
    print("DC Motor Simulation - Mechanical Object Rotation")
    print("=" * 50)
    
    # Create simulation instance
    motor = DCMotorSimulation()
    
    # Run simulation
    print("Running simulation...")
    t, theta, omega, ia = motor.simulate()
    
    # Display results
    final_angle = np.degrees(theta[-1])
    final_speed = omega[-1]
    max_current = np.max(np.abs(ia))
    
    print(f"\nSimulation Results:")
    print(f"Final rotation angle: {final_angle:.2f} degrees")
    print(f"Final angular velocity: {final_speed:.2f} rad/s")
    print(f"Maximum current: {max_current:.2f} A")
    
    # Plot results
    motor.plot_results(t, theta, omega, ia)
    
    # Create animation
    print("\nCreating rotation animation...")
    motor.animate_rotation(t, theta)
    
    return motor, t, theta, omega, ia

if __name__ == "__main__":
    motor, t, theta, omega, ia = run_simulation()
