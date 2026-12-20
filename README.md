# Golf Swing Dynamics — Mathematics Extended Essay

A numerical investigation of how time-dependent joint torque profiles affect clubhead speed in a simplified double-pendulum model of a golf swing.

## Mathematical approach

- Model the arm and club as a coupled planar double pendulum.
- Solve the coupled equations of motion for angular acceleration at each time step.
- Integrate the state using the fourth-order Runge–Kutta method (RK4).
- Compare combinations of time-dependent torque profiles, including constant, ramped, sinusoidal and delayed inputs.
- Calculate the final clubhead speed and visualise the results as a heatmap.

## Run the simulation

The implementation is in [`Extended_Essay_Final.ipynb`](Extended_Essay_Final.ipynb).

```bash
python -m pip install numpy matplotlib notebook
python -m jupyter notebook Extended_Essay_Final.ipynb
```

Run the notebook cells in order. The default simulation duration is 0.26 seconds, with a time step of 0.001 seconds.

## Scope

This is a mathematical research model, not a validated biomechanical model. It represents the swing using two rigid links and prescribed torques; results are conditional on the model assumptions, parameters and initial conditions.
