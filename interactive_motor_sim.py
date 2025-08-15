"""
Interactive DC Motor Simulation with GUI controls
Allows real-time parameter adjustment and visualization
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button
import matplotlib.animation as animation
from dc_motor_simulation import DCMotorSimulation

class InteractiveMotorSim:
    """Interactive DC motor simulation with GUI controls"""
    
    def __init__(self):
        self.motor = DCMotorSimulation()
        self.fig = None
        self.axes = None
        self.sliders = {}
        self.animation = None
        
    def create_gui(self):
        """Create the interactive GUI with controls"""
        
        # Create figure and subplots
        self.fig = plt.figure(figsize=(15, 10))
        
        # Main simulation plot
        self.ax_main = plt.subplot2grid((4, 3), (0, 0), colspan=3, rowspan=2)
        self.ax_slider1 = plt.subplot2grid((4, 3), (2, 0), colspan=3)
        self.ax_slider2 = plt.subplot2grid((4, 3), (3, 0), colspan=3)
        
        # Create sliders
        slider_height = 0.03
        
        # Voltage slider
        self.ax_voltage = plt.axes([0.1, 0.15, 0.8, slider_height])
        self.sliders['voltage'] = Slider(self.ax_voltage, 'Voltage (V)', 
                                       0, 24, valinit=self.motor.Va)
        
        # Resistance slider
        self.ax_resistance = plt.axes([0.1, 0.1, 0.8, slider_height])
        self.sliders['resistance'] = Slider(self.ax_resistance, 'Resistance (Ω)', 
                                          0.1, 5.0, valinit=self.motor.Ra)
        
        # Inertia slider
        self.ax_inertia = plt.axes([0.1, 0.05, 0.8, slider_height])
        self.sliders['inertia'] = Slider(self.ax_inertia, 'Inertia (kg·m²)', 
                                       0.0001, 0.01, valinit=self.motor.J)
        
        # Update button
        self.ax_button = plt.axes([0.4, 0.01, 0.2, 0.03])
        self.button = Button(self.ax_button, 'Update Simulation')
        
        # Connect events
        self.button.on_clicked(self.update_simulation)
        for slider in self.sliders.values():
            slider.on_changed(self.update_simulation)
        
        # Initial plot
        self.update_simulation(None)
        
    def update_simulation(self, val):
        """Update simulation with new parameters"""
        
        # Update motor parameters from sliders
        self.motor.Va = self.sliders['voltage'].val
        self.motor.Ra = self.sliders['resistance'].val
        self.motor.J = self.sliders['inertia'].val
        
        # Run simulation
        t, theta, omega, ia = self.motor.simulate()
        
        # Clear and update plot
        self.ax_main.clear()
        
        # Plot results
        self.ax_main.plot(t, np.degrees(theta), 'b-', label='Position (deg)', linewidth=2)
        self.ax_main.plot(t, omega, 'r--', label='Speed (rad/s)', linewidth=2)
        self.ax_main.plot(t, ia, 'g-.', label='Current (A)', linewidth=2)
        
        self.ax_main.set_xlabel('Time (s)')
        self.ax_main.set_ylabel('Values')
        self.ax_main.set_title('DC Motor Response')
        self.ax_main.legend()
        self.ax_main.grid(True)
        
        # Add parameter info
        param_text = f'Voltage: {self.motor.Va:.1f}V\nResistance: {self.motor.Ra:.2f}Ω\nInertia: {self.motor.J:.4f}kg·m²'
        self.ax_main.text(0.02, 0.95, param_text, transform=self.ax_main.transAxes, 
                         verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
        
        plt.draw()

def run_interactive_sim():
    """Run the interactive simulation"""
    print("Starting Interactive DC Motor Simulation...")
    
    sim = InteractiveMotorSim()
    sim.create_gui()
    
    plt.show()

if __name__ == "__main__":
    run_interactive_sim()
