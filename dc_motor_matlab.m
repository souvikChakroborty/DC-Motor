%% DC Motor Mechanical Rotation Simulation - MATLAB Script
% This script models DC motor dynamics and visualizes mechanical rotation
% Can be called from Python using MATLAB Engine API

function [t, theta, omega, i] = dc_motor_matlab(V, L, R, Kb, Kt, J, B, t_end, dt)
    % DC Motor Parameters:
    % V - Applied voltage (V)
    % L - Armature inductance (H)
    % R - Armature resistance (Ω)
    % Kb - Back EMF constant (V·s/rad)
    % Kt - Torque constant (N·m/A)
    % J - Rotor inertia (kg·m²)
    % B - Damping coefficient (N·m·s/rad)
    % t_end - Simulation end time (s)
    % dt - Time step (s)

    % Default parameters if not provided
    if nargin < 9
        dt = 0.01;
    end
    if nargin < 8
        t_end = 2.0;
    end
    if nargin < 7
        % Sample motor parameters (small DC motor)
        V = 12;      % 12V supply
        L = 0.001;   % 1 mH inductance
        R = 1.0;     % 1 Ω resistance
        Kb = 0.01;   % 0.01 V·s/rad
        Kt = 0.01;   % 0.01 N·m/A
        J = 0.001;   % 1e-3 kg·m² inertia
        B = 0.0001;  % 0.0001 N·m·s/rad damping
    end

    % Time vector
    t = 0:dt:t_end;
    
    % Initial conditions: [theta, omega, i]
    % theta - angular position (rad)
    % omega - angular velocity (rad/s)
    % i - armature current (A)
    x0 = [0; 0; 0];
    
    % Solve ODE
    [t, x] = ode45(@(t, x) dc_motor_ode(t, x, V, L, R, Kb, Kt, J, B), t, x0);
    
    % Extract results
    theta = x(:, 1);    % Angular position (rad)
    omega = x(:, 2);    % Angular velocity (rad/s)
    i = x(:, 3);        % Armature current (A)
    
    % Convert to degrees for display
    theta_deg = rad2deg(theta);
    
    % Plot results
    figure('Name', 'DC Motor Mechanical Rotation', 'Position', [100, 100, 1200, 500]);
    
    % Subplot 1: Angular velocity vs time
    subplot(2, 2, 1);
    plot(t, omega, 'b-', 'LineWidth', 2);
    xlabel('Time (s)');
    ylabel('Angular Velocity (rad/s)');
    title('Motor Speed Response');
    grid on;
    
    % Subplot 2: Rotation angle vs time
    subplot(2, 2, 2);
    plot(t, theta_deg, 'r-', 'LineWidth', 2);
    xlabel('Time (s)');
    ylabel('Rotation Angle (degrees)');
    title('Mechanical Rotation Angle');
    grid on;
    
    % Subplot 3: Current vs time
    subplot(2, 2, 3);
    plot(t, i, 'g-', 'LineWidth', 2);
    xlabel('Time (s)');
    ylabel('Armature Current (A)');
    title('Motor Current');
    grid on;
    
    % Subplot 4: Phase portrait
    subplot(2, 2, 4);
    plot(theta_deg, omega, 'm-', 'LineWidth', 2);
    xlabel('Rotation Angle (degrees)');
    ylabel('Angular Velocity (rad/s)');
    title('Phase Portrait');
    grid on;
    
    % Animation of motor shaft rotation
    figure('Name', 'Motor Shaft Rotation Animation', 'Position', [400, 400, 600, 600]);
    ax = axes;
    axis equal;
    grid on;
    hold on;
    xlim([-2, 2]);
    ylim([-2, 2]);
    title('DC Motor Shaft Rotation');
    
    % Create motor shaft visualization
    shaft = plot([0, 1.5], [0, 0], 'b-', 'LineWidth', 4);
    center = plot(0, 0, 'ro', 'MarkerSize', 10, 'MarkerFaceColor', 'r');
    
    % Animation loop
    for k = 1:10:length(t)
        angle = theta(k);
        x_end = 1.5 * cos(angle);
        y_end = 1.5 * sin(angle);
        
        set(shaft, 'XData', [0, x_end], 'YData', [0, y_end]);
        
        % Add rotation indicator
        text(-1.5, 1.5, sprintf('Angle: %.1f°', theta_deg(k)), ...
             'FontSize', 12, 'Color', 'blue');
        
        drawnow;
        pause(0.05);
    end
    
    % Final message
    fprintf('DC Motor Simulation Complete!\n');
    fprintf('Final rotation: %.1f degrees (%.1f full rotations)\n', ...
            theta_deg(end), theta_deg(end)/360);
    fprintf('Final angular velocity: %.2f rad/s\n', omega(end));
end

%% ODE function for DC motor dynamics
function dx = dc_motor_ode(t, x, V, L, R, Kb, Kt, J, B)
    % State variables
    theta = x(1);  % Angular position (rad)
    omega = x(2);  % Angular velocity (rad/s)
    i = x(3);      % Armature current (A)
    
    % DC motor differential equations
    % Electrical: L*(di/dt) + R*i + Kb*ω = V
    di_dt = (V - R*i - Kb*omega) / L;
    
    % Mechanical: J*(dω/dt) + B*ω = Kt*i
    domega_dt = (Kt*i - B*omega) / J;
    
    % Angular velocity is derivative of position
    dtheta_dt = omega;
    
    % State derivatives
    dx = [dtheta_dt; domega_dt; di_dt];
end

%% Standalone execution for testing
if ~isdeployed && ~ismcc
    % Run with sample parameters when executed directly
    fprintf('Running DC Motor Simulation with sample parameters...\n');
    [t, theta, omega, i] = dc_motor_matlab();
end
