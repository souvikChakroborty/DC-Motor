"""
DC Motor Mechanical Rotation Visualization
Shows actual 3D mechanical rotation of a DC motor with realistic visualization
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.animation as animation
from matplotlib.patches import Circle, Rectangle
import matplotlib.patches as patches
from scipy.integrate import odeint
import time

class DCMotorMechanicalRotation:
    """
    Realistic 3D DC Motor Mechanical Rotation Visualization
    Shows actual motor components rotating with accurate physics
    """
    
    def __init__(self):
        # Real DC motor parameters (12V hobby motor)
        self.Ra = 1.2      # Armature resistance (Ohm)
        self.La = 0.0015   # Armature inductance (H)
        self.Kt = 0.008    # Torque constant (N·m/A)
        self.Ke = 0.008    # Back EMF constant (V·s/rad)
        self.J = 0.0008    # Moment of inertia (kg·m²)
        self.B = 0.0002    # Damping coefficient (N·m·s/rad)
        
        # Motor geometry (realistic dimensions in mm)
        self.motor_length = 50
        self.motor_diameter = 36
        self.shaft_diameter = 6
        self.shaft_length = 25
        
        # Simulation parameters
        self.Va = 12.0     # Applied voltage (V)
        self.t_start = 0
        self.t_end = 3.0
        self.dt = 0.005
        
        # Visualization
        self.fig = None
        self.ax_3d = None
        self.ax_2d = None
        
    def motor_dynamics(self, state, t):
        """DC motor state-space equations"""
        theta, omega, ia = state
        
        # Electrical equation
        dia_dt = (self.Va - self.Ra * ia - self.Ke * omega) / self.La
        
        # Mechanical equation
        domega_dt = (self.Kt * ia - self.B * omega) / self.J
        
        # Angular velocity is derivative of position
        dtheta_dt = omega
        
        return [dtheta_dt, domega_dt, dia_dt]
    
    def simulate(self):
        """Run the motor simulation"""
        t = np.arange(self.t_start, self.t_end, self.dt)
        
        # Initial conditions: [theta0, omega0, ia0]
        initial_state = [0, 0, 0]
        
        # Solve ODE
        solution = odeint(self.motor_dynamics, initial_state, t)
        
        theta = solution[:, 0]
        omega = solution[:, 1]
        ia = solution[:, 2]
        
        return t, theta, omega, ia
    
    def create_3d_motor_visualization(self):
        """Create 3D motor visualization with rotating components"""
        
        # Create figure with subplots
        self.fig = plt.figure(figsize=(16, 10))
        
        # 3D motor view
        self.ax_3d = self.fig.add_subplot(2, 2, 1, projection='3d')
        self.ax_3d.set_title('DC Motor 3D Mechanical Rotation', fontsize=14, fontweight='bold')
        
        # 2D cross-section view
        self.ax_2d = self.fig.add_subplot(2, 2, 2)
        self.ax_2d.set_title('Motor Cross-Section', fontsize=14, fontweight='bold')
        
        # Performance plots
        self.ax_speed = self.fig.add_subplot(2, 2, 3)
        self.ax_current = self.fig.add_subplot(2, 2, 4)
        
        # Set up 3D axes
        self.ax_3d.set_xlim([-30, 30])
        self.ax_3d.set_ylim([-30, 30])
        self.ax_3d.set_zlim([-30, 30])
        self.ax_3d.set_xlabel('X (mm)')
        self.ax_3d.set_ylabel('Y (mm)')
        self.ax_3d.set_zlabel('Z (mm)')
        
        # Set up 2D axes
        self.ax_2d.set_xlim([-25, 25])
        self.ax_2d.set_ylim([-25, 25])
        self.ax_2d.set_aspect('equal')
        self.ax_2d.grid(True)
        self.ax_2d.set_xlabel('X (mm)')
        self.ax_2d.set_ylabel('Y (mm)')
        
        plt.tight_layout()
        
    def draw_3d_motor(self, angle):
        """Draw 3D motor with rotating shaft"""
        
        # Clear previous plots
        self.ax_3d.clear()
        self.ax_2d.clear()
        
        # Set up 3D axes
        self.ax_3d.set_xlim([-30, 30])
        self.ax_3d.set_ylim([-30, 30])
        self.ax_3d.set_zlim([-30, 30])
        self.ax_3d.set_xlabel('X (mm)')
        self.ax_3d.set_ylabel('Y (mm)')
        self.ax_3d.set_zlabel('Z (mm)')
        self.ax_3d.set_title('DC Motor 3D Mechanical Rotation', fontsize=14, fontweight='bold')
        
        # Motor housing (cylinder)
        z = np.linspace(-self.motor_length/2, self.motor_length/2, 20)
        theta_housing = np.linspace(0, 2*np.pi, 20)
        theta_housing, z_housing = np.meshgrid(theta_housing, z)
        x_housing = (self.motor_diameter/2) * np.cos(theta_housing)
        y_housing = (self.motor_diameter/2) * np.sin(theta_housing)
        
        self.ax_3d.plot_surface(x_housing, y_housing, z_housing, 
                               alpha=0.3, color='gray', edgecolor='none')
        
        # Rotating shaft
        shaft_z = np.linspace(-self.shaft_length/2, self.shaft_length/2, 10)
        shaft_x = np.zeros_like(shaft_z)
        shaft_y = np.zeros_like(shaft_z)
        
        # Rotate shaft based on angle
        cos_a = np.cos(angle)
        sin_a = np.sin(angle)
        
        # Create shaft visualization
        for i in range(len(shaft_z)):
            # Main shaft
            x_rot = shaft_x[i] * cos_a - shaft_y[i] * sin_a
            y_rot = shaft_x[i] * sin_a + shaft_y[i] * cos_a
            self.ax_3d.plot([x_rot-2, x_rot+2], [y_rot-2, y_rot+2], [shaft_z[i], shaft_z[i]], 
                           'b-', linewidth=3)
        
        # Add rotation indicator (propeller-like)
        prop_length = 20
        prop_x = prop_length * np.cos(angle)
        prop_y = prop_length * np.sin(angle)
        
        self.ax_3d.plot([0, prop_x], [0, prop_y], [0, 0], 'r-', linewidth=4)
        self.ax_3d.plot([0, -prop_x], [0, -prop_y], [0, 0], 'r-', linewidth=4)
        
        # Add end caps
        self.ax_3d.scatter([0], [0], [self.motor_length/2], color='red', s=50)
        self.ax_3d.scatter([0], [0], [-self.motor_length/2], color='red', s=50)
        
    def draw_2d_cross_section(self, angle):
        """Draw 2D cross-section of motor"""
        
        # Motor housing (circle)
        housing = plt.Circle((0, 0), self.motor_diameter/2, 
                           fill=False, color='black', linewidth=2)
        self.ax_2d.add_patch(housing)
        
        # Stator (outer ring)
        stator = plt.Circle((0, 0), self.motor_diameter/2 - 3, 
                          fill=False, color='blue', linewidth=1.5)
        self.ax_2d.add_patch(stator)
        
        # Rotor (inner circle)
        rotor = plt.Circle((0, 0), self.motor_diameter/2 - 8, 
                         fill=True, color='lightblue', alpha=0.7)
        self.ax_2d.add_patch(rotor)
        
        # Shaft
        shaft = plt.Circle((0, 0), self.shaft_diameter/2, 
                         fill=True, color='darkgray')
        self.ax_2d.add_patch(shaft)
        
        # Rotor bars (simulated)
        for i in range(8):
            bar_angle = i * np.pi/4 + angle
            x1 = (self.motor_diameter/2 - 8) * np.cos(bar_angle)
            y1 = (self.motor_diameter/2 - 8) * np.sin(bar_angle)
            x2 = (self.motor_diameter/2 - 3) * np.cos(bar_angle)
            y2 = (self.motor_diameter/2 - 3) * np.sin(bar_angle)
            self.ax_2d.plot([x1, x2], [y1, y2], 'k-', linewidth=2)
        
        # Rotation indicator
        indicator_x = 15 * np.cos(angle)
        indicator_y = 15 * np.sin(angle)
        self.ax_2d.arrow(0, 0, indicator_x, indicator_y, 
                        head_width=2, head_length=2, 
                        fc='red', ec='red', linewidth=2)
        
        # Angle display
        self.ax_2d.text(-20, 20, f'Rotation: {np.degrees(angle):.1f}°', 
                       fontsize=12, bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.7))
        
        self.ax_2d.set_aspect('equal')
        self.ax_2d.grid(True)
        self.ax_2d.set_xlabel('X (mm)')
        self.ax_2d.set_ylabel('Y (mm)')
        self.ax_2d.set_title('Motor Cross-Section View', fontsize=14, fontweight='bold')
        
    def update_performance_plots(self, t, theta, omega, ia, frame):
        """Update performance plots during animation"""
        
        # Clear previous plots
        self.ax_speed.clear()
        self.ax_current.clear()
        
        # Speed plot
        self.ax_speed.plot(t[:frame+1], omega[:frame+1], 'b-', linewidth=2)
        self.ax_speed.set_xlabel('Time (s)')
        self.ax_speed.set_ylabel('Angular Velocity (rad/s)')
        self.ax_speed.set_title('Motor Speed Response')
        self.ax_speed.grid(True)
        self.ax_speed.set_ylim([0, max(omega)*1.1])
        
        # Current plot
        self.ax_current.plot(t[:frame+1], ia[:frame+1], 'g-', linewidth=2)
        self.ax_current.set_xlabel('Time (s)')
        self.ax_current.set_ylabel('Armature Current (A)')
        self.ax_current.set_title('Motor Current')
        self.ax_current.grid(True)
        self.ax_current.set_ylim([0, max(ia)*1.1])
        
    def animate_mechanical_rotation(self):
        """Create animation showing actual mechanical rotation"""
        
        # Run simulation
        print("Running DC motor simulation...")
        t, theta, omega, ia = self.simulate()
        
        # Create visualization
        self.create_3d_motor_visualization()
        
        # Animation parameters
        frames = len(t)
        interval = 50  # milliseconds
        
        def animate(frame):
            # Get current angle
            current_angle = theta[frame]
            
            # Update 3D motor
            self.draw_3d_motor(current_angle)
            
            # Update 2D cross-section
            self.draw_2d_cross_section(current_angle)
            
            # Update performance plots
            self.update_performance_plots(t, theta, omega, ia, frame)
            
            # Update figure
            plt.tight_layout()
            
            return []
        
        # Create animation
        anim = animation.FuncAnimation(self.fig, animate, frames=frames,
                                     interval=interval, blit=False, repeat=True)
        
        return anim, t, theta, omega, ia
    
    def run_realistic_simulation(self):
        """Run complete realistic motor simulation"""
        print("DC Motor Mechanical Rotation Simulation")
        print("=" * 50)
        print("Motor Parameters:")
        print(f"  Voltage: {self.Va} V")
        print(f"  Resistance: {self.Ra} Ω")
        print(f"  Inductance: {self.La*1000} mH")
        print(f"  Torque constant: {self.Kt} N·m/A")
        print(f"  Back EMF constant: {self.Ke} V·s/rad")
        print(f"  Moment of inertia: {self.J} kg·m²")
        print(f"  Damping: {self.B} N·m·s/rad")
        
        # Run animation
        anim, t, theta, omega, ia = self.animate_mechanical_rotation()
        
        # Display final results
        final_angle_deg = np.degrees(theta[-1])
        final_speed = omega[-1]
        max_current = np.max(np.abs(ia))
        
        print(f"\nSimulation Results:")
        print(f"  Final rotation angle: {final_angle_deg:.2f} degrees")
        print(f"  Final angular velocity: {final_speed:.2f} rad/s")
        print(f"  Maximum current: {max_current:.3f} A")
        print(f"  Full rotations: {final_angle_deg/360:.2f}")
        
        plt.show()
        
        return anim, t, theta, omega, ia

def run_mechanical_rotation_demo():
    """Run the mechanical rotation demonstration"""
    motor_vis = DCMotorMechanicalRotation()
    return motor_vis.run_realistic_simulation()

if __name__ == "__main__":
    run_mechanical_rotation_demo()
