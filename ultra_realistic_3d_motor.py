"""
Ultra-Realistic 3D DC Motor Visualization
Shows actual 775 DC motor with realistic components and textures
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.animation as animation
from scipy.integrate import odeint
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch
import matplotlib.patheffects as path_effects

class UltraRealistic3DDCMotor:
    """
    Ultra-realistic 3D DC motor with actual 775 motor specifications
    """
    
    def __init__(self):
        # Actual 775 DC motor specifications
        self.specs = {
            'length': 66.7,      # mm
            'diameter': 42.0,    # mm
            'shaft_diameter': 5.0,   # mm
            'shaft_length': 17.0,    # mm
            'mounting_holes': 4,
            'mounting_diameter': 29.0,  # mm
            'mounting_spacing': 24.0    # mm
        }
        
        # Real 775 motor electrical parameters
        self.Ra = 0.5      # Armature resistance (Ohm)
        self.La = 0.0001   # Armature inductance (H)
        self.Kt = 0.023    # Torque constant (N·m/A)
        self.Ke = 0.023    # Back EMF constant (V·s/rad)
        self.J = 0.0005    # Moment of inertia (kg·m²)
        self.B = 0.0001    # Damping coefficient (N·m·s/rad)
        
        # Realistic colors
        self.colors = {
            'housing': '#2C3E50',      # Dark metallic
            'shaft': '#BDC3C7',        # Steel
            'rotor': '#34495E',        # Dark metallic
            'winding': '#CD7F32',      # Copper
            'magnet': '#34495E',       # Permanent magnet
            'bearing': '#95A5A6',      # Silver
            'terminal': '#F39C12',     # Brass
            'cooling': '#E74C3C'       # Red cooling vents
        }
        
        # Simulation state
        self.current_angle = 0.0
        self.current_speed = 0.0
        self.current_current = 0.0
        
    def motor_dynamics(self, state, t, Va):
        """Real 775 motor dynamics"""
        theta, omega, ia = state
        
        # Electrical equation
        dia_dt = (Va - self.Ra * ia - self.Ke * omega) / self.La
        
        # Mechanical equation
        domega_dt = (self.Kt * ia - self.B * omega) / self.J
        
        # Angular position
        dtheta_dt = omega
        
        return [dtheta_dt, domega_dt, dia_dt]
    
    def simulate(self, Va=12.0):
        """Simulate real 775 motor"""
        t = np.linspace(0, 5, 500)
        initial_state = [0, 0, 0]
        
        solution = odeint(self.motor_dynamics, initial_state, t, args=(Va,))
        
        theta = solution[:, 0]
        omega = solution[:, 1]
        ia = solution[:, 2]
        
        return t, theta, omega, ia
    
    def draw_realistic_motor(self, ax, angle):
        """Draw ultra-realistic 775 DC motor"""
        
        # Clear previous
        ax.clear()
        
        # Set up axes
        ax.set_xlim([-30, 30])
        ax.set_ylim([-30, 30])
        ax.set_zlim([-40, 40])
        ax.set_xlabel('X (mm)', fontsize=12)
        ax.set_ylabel('Y (mm)', fontsize=12)
        ax.set_zlabel('Z (mm)', fontsize=12)
        
        # Main housing - realistic 775 motor body
        z_body = np.linspace(-self.specs['length']/2, self.specs['length']/2, 50)
        theta_body = np.linspace(0, 2*np.pi, 50)
        theta_grid, z_grid = np.meshgrid(theta_body, z_body)
        
        x_body = (self.specs['diameter']/2) * np.cos(theta_grid)
        y_body = (self.specs['diameter']/2) * np.sin(theta_grid)
        
        # Draw motor housing with realistic texture
        ax.plot_surface(x_body, y_body, z_grid, 
                       color=self.colors['housing'], 
                       alpha=0.9,
                       linewidth=0.5,
                       edgecolor='black',
                       shade=True)
        
        # Cooling vents (realistic 775 motor feature)
        for vent_z in [-20, -10, 0, 10, 20]:
            vent_width = 8
            vent_theta = np.linspace(-vent_width/self.specs['diameter'], 
                                   vent_width/self.specs['diameter'], 10)
            vent_x = (self.specs['diameter']/2) * np.cos(vent_theta)
            vent_y = (self.specs['diameter']/2) * np.sin(vent_theta)
            vent_z_line = np.full_like(vent_x, vent_z)
            ax.plot(vent_x, vent_y, vent_z_line, 
                   color=self.colors['cooling'], linewidth=3)
        
        # Mounting holes (4 holes at 90 degrees)
        for i in range(4):
            hole_angle = i * np.pi/2
            x_hole = (self.specs['mounting_diameter']/2) * np.cos(hole_angle)
            y_hole = (self.specs['mounting_diameter']/2) * np.sin(hole_angle)
            
            # Draw mounting holes
            hole_z = np.linspace(-self.specs['length']/2 - 2, 
                               -self.specs['length']/2 + 2, 5)
            hole_x = x_hole + 1.5 * np.cos(np.linspace(0, 2*np.pi, 10))
            hole_y = y_hole + 1.5 * np.sin(np.linspace(0, 2*np.pi, 10))
            hole_z_grid = np.tile(hole_z, (len(hole_x), 1)).T
            
            ax.plot_surface(hole_x[:, None], hole_y[:, None], hole_z_grid,
                           color='black', alpha=0.8)
        
        # Rotor assembly
        rotor_radius = 15.0
        z_rotor = np.linspace(-25, 25, 30)
        theta_rotor = np.linspace(0, 2*np.pi, 30)
        theta_rotor_grid, z_rotor_grid = np.meshgrid(theta_rotor, z_rotor)
        
        x_rotor = rotor_radius * np.cos(theta_rotor_grid + angle)
        y_rotor = rotor_radius * np.sin(theta_rotor_grid + angle)
        
        ax.plot_surface(x_rotor, y_rotor, z_rotor_grid,
                       color=self.colors['rotor'], 
                       alpha=0.8,
                       linewidth=0.3,
                       edgecolor='black')
        
        # Copper windings (realistic rotor slots)
        for slot in range(12):
            slot_angle = slot * (2*np.pi/12) + angle
            x_slot = (rotor_radius + 2) * np.cos(slot_angle)
            y_slot = (rotor_radius + 2) * np.sin(slot_angle)
            
            # Winding bars
            z_winding = np.linspace(-20, 20, 20)
            x_winding = x_slot * np.ones_like(z_winding)
            y_winding = y_slot * np.ones_like(z_winding)
            
            ax.plot(x_winding, y_winding, z_winding, 
                   color=self.colors['winding'], 
                   linewidth=4, alpha=0.9)
        
        # Permanent magnets (4 magnets)
        for i in range(4):
            magnet_angle = i * (np.pi/2)
            x_magnet = (self.specs['diameter']/2 - 3) * np.cos(magnet_angle)
            y_magnet = (self.specs['diameter']/2 - 3) * np.sin(magnet_angle)
            
            # Magnet representation
            magnet_z = np.linspace(-15, 15, 10)
            magnet_x = x_magnet * np.ones_like(magnet_z)
            magnet_y = y_magnet * np.ones_like(magnet_z)
            
            ax.plot(magnet_x, magnet_y, magnet_z, 
                   color=self.colors['magnet'], 
                   linewidth=8, alpha=0.7)
        
        # Main shaft with keyway
        shaft_radius = self.specs['shaft_diameter']/2
        shaft_length = self.specs['shaft_length'] + 15
        
        z_shaft = np.linspace(-shaft_length/2, shaft_length/2, 20)
        theta_shaft = np.linspace(0, 2*np.pi, 20)
        theta_shaft_grid, z_shaft_grid = np.meshgrid(theta_shaft, z_shaft)
        
        x_shaft = shaft_radius * np.cos(theta_shaft_grid + angle)
        y_shaft = shaft_radius * np.sin(theta_shaft_grid + angle)
        
        ax.plot_surface(x_shaft, y_shaft, z_shaft_grid,
                       color=self.colors['shaft'], 
                       alpha=1.0,
                       linewidth=0.2,
                       edgecolor='black')
        
        # Keyway on shaft
        keyway_width = 2.0
        keyway_depth = 1.0
        
        keyway_z = np.linspace(-shaft_length/2, shaft_length/2, 10)
        keyway_x = (shaft_radius - keyway_depth) * np.ones_like(keyway_z)
        keyway_y = np.linspace(-keyway_width/2, keyway_width/2, 10)
        
        keyway_x_grid, keyway_z_grid = np.meshgrid(keyway_x, keyway_z)
        keyway_y_grid = np.tile(keyway_y, (len(keyway_z), 1))
        
        # Rotate keyway with shaft
        cos_a = np.cos(angle)
        sin_a = np.sin(angle)
        
        x_keyway_rot = keyway_x_grid * cos_a - keyway_y_grid * sin_a
        y_keyway_rot = keyway_x_grid * sin_a + keyway_y_grid * cos_a
        
        ax.plot_surface(x_keyway_rot, y_keyway_rot, keyway_z_grid,
                       color='black', alpha=0.8)
        
        # Front bearing
        bearing_radius = 8.0
        bearing_width = 6.0
        
        z_bearing = self.specs['length']/2 - bearing_width/2
        z_bearing_range = np.linspace(z_bearing - bearing_width/2, 
                                    z_bearing + bearing_width/2, 10)
        theta_bearing = np.linspace(0, 2*np.pi, 20)
        theta_bearing_grid, z_bearing_grid = np.meshgrid(theta_bearing, z_bearing_range)
        
        x_bearing = bearing_radius * np.cos(theta_bearing_grid)
        y_bearing = bearing_radius * np.sin(theta_bearing_grid)
        
        ax.plot_surface(x_bearing, y_bearing, z_bearing_grid,
                       color=self.colors['bearing'], 
                       alpha=0.8,
                       linewidth=0.2)
        
        # Rear bearing
        z_bearing_rear = -self.specs['length']/2 + bearing_width/2
        z_bearing_rear_range = np.linspace(z_bearing_rear - bearing_width/2, 
                                         z_bearing_rear + bearing_width/2, 10)
        theta_bearing_rear_grid, z_bearing_rear_grid = np.meshgrid(theta_bearing, z_bearing_rear_range)
        
        x_bearing_rear = bearing_radius * np.cos(theta_bearing_rear_grid)
        y_bearing_rear = bearing_radius * np.sin(theta_bearing_rear_grid)
        
        ax.plot_surface(x_bearing_rear, y_bearing_rear, z_bearing_rear_grid,
                       color=self.colors['bearing'], 
                       alpha=0.8,
                       linewidth=0.2)
        
        # Electrical terminals
        terminal_x = self.specs['diameter']/2 + 3
        terminal_y = 0
        terminal_z_positions = [15, -15]
        
        for terminal_z in terminal_z_positions:
            terminal_z_range = np.linspace(terminal_z - 2, terminal_z + 2, 5)
            theta_terminal = np.linspace(0, 2*np.pi, 10)
            theta_terminal_grid, z_terminal_grid = np.meshgrid(theta_terminal, terminal_z_range)
            
            x_terminal = terminal_x + 2 * np.cos(theta_terminal_grid)
            y_terminal = terminal_y + 2 * np.sin(theta_terminal_grid)
            
            ax.plot_surface(x_terminal, y_terminal, z_terminal_grid,
                           color=self.colors['terminal'], 
                           alpha=0.9)
        
        # Rotation indicator arrow
        arrow_length = 25
        arrow_x = arrow_length * np.cos(angle)
        arrow_y = arrow_length * np.sin(angle)
        
        ax.quiver(0, 0, 0, arrow_x, arrow_y, 0, 
                 length=arrow_length, normalize=True, 
                 color='red', linewidth=3, arrow_length_ratio=0.3)
        
        # Display current values
        info_text = f'775 DC Motor\nRotation: {np.degrees(angle):.1f}°\nSpeed: {self.current_speed:.1f} rad/s\nCurrent: {self.current_current:.2f} A'
        ax.text2D(0.05, 0.95, info_text, transform=ax.transAxes, 
                 fontsize=12, verticalalignment='top',
                 bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.8))
    
    def create_realistic_animation(self):
        """Create ultra-realistic 775 motor animation"""
        
        fig = plt.figure(figsize=(20, 12))
        ax = fig.add_subplot(111, projection='3d')
        
        # Run simulation
        t, theta, omega, ia = self.simulate()
        
        def animate(frame):
            self.current_angle = theta[frame]
            self.current_speed = omega[frame]
            self.current_current = ia[frame]
            
            self.draw_realistic_motor(ax)
            
            # Update title
            fig.suptitle('Ultra-Realistic 775 DC Motor - Mechanical Rotation', 
                        fontsize=16, fontweight='bold')
        
        anim = animation.FuncAnimation(fig, animate, frames=len(t), 
                                     interval=50, blit=False, repeat=True)
        
        return anim, t, theta, omega, ia
    
    def run_realistic_simulation(self):
        """Run ultra-realistic 775 motor simulation"""
        print("Ultra-Realistic 775 DC Motor Simulation")
        print("=" * 60)
        print("Motor Specifications:")
        print(f"  Model: 775 DC Motor")
        print(f"  Length: {self.specs['length']} mm")
        print(f"  Diameter: {self.specs['diameter']} mm")
        print(f"  Shaft: {self.specs['shaft_diameter']} mm × {self.specs['shaft_length']} mm")
        print(f"  Mounting: 4 holes at {self.specs['mounting_diameter']} mm")
        print(f"\nElectrical Parameters:")
        print(f"  Voltage: 12V")
        print(f"  Resistance: {self.Ra} Ω")
        print(f"  Torque constant: {self.Kt} N·m/A")
        
        # Create animation
        anim, t, theta, omega, ia = self.create_realistic_animation()
        
        # Display results
        final_angle = np.degrees(theta[-1])
        final_speed = omega[-1]
        max_current = np.max(np.abs(ia))
        
        print(f"\nSimulation Results:")
        print(f"  Final rotation: {final_angle:.1f} degrees")
        print(f"  Final speed: {final_speed:.1f} rad/s")
        print(f"  Max current: {max_current:.2f} A")
        print(f"  Full rotations: {final_angle/360:.1f}")
        
        plt.tight_layout()
        plt.show()
        
        return anim, t, theta, omega, ia

def run_ultra_realistic_demo():
    """Run ultra-realistic 775 motor demonstration"""
    motor = UltraRealistic3DDCMotor()
    return motor.run_realistic_simulation()

if __name__ == "__main__":
    run_ultra_realistic_demo()
