"""
Real-time Interactive DC Motor Mechanical Rotation
Provides live control over motor parameters with immediate visual feedback
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.animation as animation
from matplotlib.widgets import Slider, Button, RadioButtons
import threading
import time
from scipy.integrate import odeint

class RealTimeMotorRotation:
    """
    Real-time interactive DC motor rotation with live parameter control
    """
    
    def __init__(self):
        # Motor parameters
        self.Ra = 1.2
        self.La = 0.0015
        self.Kt = 0.008
        self.Ke = 0.008
        self.J = 0.0008
        self.B = 0.0002
        
        # Real-time parameters
        self.Va = 12.0
        self.current_angle = 0.0
        self.current_speed = 0.0
        self.current_current = 0.0
        
        # Simulation state
        self.is_running = False
        self.simulation_thread = None
        self.time_elapsed = 0.0
        
        # Visualization
        self.fig = None
        self.ax_3d = None
        self.ax_2d = None
        self.sliders = {}
        
    def motor_dynamics_realtime(self, state, t, Va):
        """Real-time motor dynamics"""
        theta, omega, ia = state
        
        # Electrical equation
        dia_dt = (Va - self.Ra * ia - self.Ke * omega) / self.La
        
        # Mechanical equation
        domega_dt = (self.Kt * ia - self.B * omega) / self.J
        
        # Angular velocity is derivative of position
        dtheta_dt = omega
        
        return [dtheta_dt, domega_dt, dia_dt]
    
    def create_realtime_interface(self):
        """Create real-time interactive interface"""
        
        # Create figure
        self.fig = plt.figure(figsize=(18, 12))
        
        # 3D motor view
        self.ax_3d = self.fig.add_subplot(2, 3, 1, projection='3d')
        self.ax_3d.set_title('Live Motor Rotation', fontsize=14, fontweight='bold')
        
        # 2D cross-section
        self.ax_2d = self.fig.add_subplot(2, 3, 2)
        self.ax_2d.set_title('Cross-Section View', fontsize=14, fontweight='bold')
        
        # Real-time plots
        self.ax_speed_rt = self.fig.add_subplot(2, 3, 3)
        self.ax_current_rt = self.fig.add_subplot(2, 3, 4)
        self.ax_torque_rt = self.fig.add_subplot(2, 3, 5)
        
        # Control panel
        self.ax_controls = self.fig.add_subplot(2, 3, 6)
        self.ax_controls.axis('off')
        
        # Create control widgets
        self.create_controls()
        
        # Initialize data storage
        self.time_data = []
        self.speed_data = []
        self.current_data = []
        self.torque_data = []
        
        # Start animation
        self.ani = animation.FuncAnimation(self.fig, self.update_realtime, 
                                         interval=50, blit=False)
        
    def create_controls(self):
        """Create interactive control widgets"""
        
        # Voltage slider
        ax_voltage = plt.axes([0.75, 0.85, 0.2, 0.03])
        self.sliders['voltage'] = Slider(ax_voltage, 'Voltage (V)', 0, 24, valinit=12)
        
        # Load torque slider
        ax_load = plt.axes([0.75, 0.80, 0.2, 0.03])
        self.sliders['load'] = Slider(ax_load, 'Load Torque (N·m)', 0, 0.1, valinit=0)
        
        # Resistance slider
        ax_resistance = plt.axes([0.75, 0.75, 0.2, 0.03])
        self.sliders['resistance'] = Slider(ax_resistance, 'Resistance (Ω)', 0.5, 5, valinit=1.2)
        
        # Start/Stop button
        ax_start = plt.axes([0.75, 0.65, 0.08, 0.05])
        self.btn_start = Button(ax_start, 'Start')
        
        ax_stop = plt.axes([0.85, 0.65, 0.08, 0.05])
        self.btn_stop = Button(ax_stop, 'Stop')
        
        # Reset button
        ax_reset = plt.axes([0.75, 0.58, 0.18, 0.05])
        self.btn_reset = Button(ax_reset, 'Reset')
        
        # Connect events
        self.btn_start.on_clicked(self.start_motor)
        self.btn_stop.on_clicked(self.stop_motor)
        self.btn_reset.on_clicked(self.reset_motor)
        
        for slider in self.sliders.values():
            slider.on_changed(self.update_parameters)
    
    def update_parameters(self, val):
        """Update motor parameters from sliders"""
        self.Va = self.sliders['voltage'].val
        self.Ra = self.sliders['resistance'].val
        self.load_torque = self.sliders['load'].val
    
    def start_motor(self, event):
        """Start the motor"""
        self.is_running = True
        if not self.simulation_thread or not self.simulation_thread.is_alive():
            self.simulation_thread = threading.Thread(target=self.simulation_loop)
            self.simulation_thread.daemon = True
            self.simulation_thread.start()
    
    def stop_motor(self, event):
        """Stop the motor"""
        self.is_running = False
    
    def reset_motor(self, event):
        """Reset motor to initial state"""
        self.is_running = False
        self.current_angle = 0.0
        self.current_speed = 0.0
        self.current_current = 0.0
        self.time_elapsed = 0.0
        self.time_data.clear()
        self.speed_data.clear()
        self.current_data.clear()
        self.torque_data.clear()
    
    def simulation_loop(self):
        """Real-time simulation loop"""
        dt = 0.01  # 10ms time step
        state = [self.current_angle, self.current_speed, self.current_current]
        
        while self.is_running:
            # Solve for next time step
            t = np.linspace(0, dt, 2)
            solution = odeint(self.motor_dynamics_realtime, state, t, args=(self.Va,))
            
            # Update state
            state = solution[-1]
            self.current_angle = state[0]
            self.current_speed = state[1]
            self.current_current = state[2]
            
            # Calculate torque
            torque = self.Kt * self.current_current - self.load_torque
            
            # Store data
            self.time_elapsed += dt
            self.time_data.append(self.time_elapsed)
            self.speed_data.append(self.current_speed)
            self.current_data.append(self.current_current)
            self.torque_data.append(torque)
            
            # Limit data storage
            if len(self.time_data) > 100:
                self.time_data.pop(0)
                self.speed_data.pop(0)
                self.current_data.pop(0)
                self.torque_data.pop(0)
            
            time.sleep(dt)
    
    def draw_3d_motor_realtime(self):
        """Draw 3D motor with current rotation"""
        
        self.ax_3d.clear()
        self.ax_3d.set_xlim([-30, 30])
        self.ax_3d.set_ylim([-30, 30])
        self.ax_3d.set_zlim([-30, 30])
        self.ax_3d.set_xlabel('X (mm)')
        self.ax_3d.set_ylabel('Y (mm)')
        self.ax_3d.set_zlabel('Z (mm)')
        self.ax_3d.set_title(f'Live Motor Rotation\n{np.degrees(self.current_angle):.1f}°', 
                           fontsize=12, fontweight='bold')
        
        # Motor housing
        z = np.linspace(-25, 25, 20)
        theta = np.linspace(0, 2*np.pi, 20)
        theta, z = np.meshgrid(theta, z)
        x = 18 * np.cos(theta)
        y = 18 * np.sin(theta)
        self.ax_3d.plot_surface(x, y, z, alpha=0.3, color='gray')
        
        # Rotating shaft
        shaft_z = np.linspace(-15, 15, 10)
        cos_a = np.cos(self.current_angle)
        sin_a = np.sin(self.current_angle)
        
        # Shaft visualization
        for z_val in shaft_z:
            x_rot = 3 * cos_a
            y_rot = 3 * sin_a
            self.ax_3d.plot([-x_rot, x_rot], [-y_rot, y_rot], [z_val, z_val], 
                           'b-', linewidth=3)
        
        # Rotation indicator
        prop_length = 20
        prop_x = prop_length * cos_a
        prop_y = prop_length * sin_a
        self.ax_3d.plot([0, prop_x], [0, prop_y], [0, 0], 'r-', linewidth=4)
        self.ax_3d.plot([0, -prop_x], [0, -prop_y], [0, 0], 'r-', linewidth=4)
        
    def draw_2d_cross_section_realtime(self):
        """Draw 2D cross-section with current rotation"""
        
        self.ax_2d.clear()
        self.ax_2d.set_xlim([-25, 25])
        self.ax_2d.set_ylim([-25, 25])
        self.ax_2d.set_aspect('equal')
        self.ax_2d.grid(True)
        self.ax_2d.set_xlabel('X (mm)')
        self.ax_2d.set_ylabel('Y (mm)')
        self.ax_2d.set_title('Cross-Section View', fontsize=12, fontweight='bold')
        
        # Motor housing
        housing = plt.Circle((0, 0), 18, fill=False, color='black', linewidth=2)
        self.ax_2d.add_patch(housing)
        
        # Rotor
        rotor = plt.Circle((0, 0), 12, fill=True, color='lightblue', alpha=0.7)
        self.ax_2d.add_patch(rotor)
        
        # Shaft
        shaft = plt.Circle((0, 0), 3, fill=True, color='darkgray')
        self.ax_2d.add_patch(shaft)
        
        # Rotation indicator
        indicator_x = 15 * np.cos(self.current_angle)
        indicator_y = 15 * np.sin(self.current_angle)
        self.ax_2d.arrow(0, 0, indicator_x, indicator_y, 
                        head_width=2, head_length=2, 
                        fc='red', ec='red', linewidth=2)
        
        # Display current values
        info_text = f'Angle: {np.degrees(self.current_angle):.1f}°\n' \
                   f'Speed: {self.current_speed:.1f} rad/s\n' \
                   f'Current: {self.current_current:.3f} A'
        self.ax_2d.text(-22, 20, info_text, fontsize=10, 
                       bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.7))
    
    def update_realtime_plots(self):
        """Update real-time performance plots"""
        
        # Speed plot
        self.ax_speed_rt.clear()
        if self.time_data:
            self.ax_speed_rt.plot(self.time_data, self.speed_data, 'b-', linewidth=2)
            self.ax_speed_rt.set_xlabel('Time (s)')
            self.ax_speed_rt.set_ylabel('Speed (rad/s)')
            self.ax_speed_rt.set_title('Real-time Speed')
            self.ax_speed_rt.grid(True)
            self.ax_speed_rt.set_ylim([0, max(self.speed_data + [50])])
        
        # Current plot
        self.ax_current_rt.clear()
        if self.time_data:
            self.ax_current_rt.plot(self.time_data, self.current_data, 'g-', linewidth=2)
            self.ax_current_rt.set_xlabel('Time (s)')
            self.ax_current_rt.set_ylabel('Current (A)')
            self.ax_current_rt.set_title('Real-time Current')
            self.ax_current_rt.grid(True)
            self.ax_current_rt.set_ylim([0, max(self.current_data + [5])])
        
        # Torque plot
        self.ax_torque_rt.clear()
        if self.time_data:
            torque = [Kt * i for i in self.current_data]
            self.ax_torque_rt.plot(self.time_data, torque, 'r-', linewidth=2)
            self.ax_torque_rt.set_xlabel('Time (s)')
            self.ax_torque_rt.set_ylabel('Torque (N·m)')
            self.ax_torque_rt.set_title('Real-time Torque')
            self.ax_torque_rt.grid(True)
    
    def update_realtime(self, frame):
        """Main update function for animation"""
        
        # Update all visualizations
        self.draw_3d_motor_realtime()
        self.draw_2d_cross_section_realtime()
        self.update_realtime_plots()
        
        plt.tight_layout()
    
    def run_realtime_simulation(self):
        """Run the real-time interactive simulation"""
        print("Real-time DC Motor Mechanical Rotation")
        print("=" * 50)
        print("Controls:")
        print("  - Use sliders to adjust parameters")
        print("  - Start/Stop buttons to control motor")
        print("  - Reset to return to initial state")
        print("\nMotor will respond in real-time to parameter changes!")
        
        self.create_realtime_interface()
        plt.show()

def run_realtime_demo():
    """Run the real-time demonstration"""
    realtime_sim = RealTimeMotorRotation()
    realtime_sim.run_realtime_simulation()

if __name__ == "__main__":
    run_realtime_demo()
