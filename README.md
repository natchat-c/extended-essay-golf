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
python -m pip install -r requirements.txt
python -m jupyter notebook Extended_Essay_Final.ipynb
```

Run the notebook cells in order. The default simulation duration is 0.26 seconds, with a time step of 0.001 seconds.

## Physical model and verification

The angles are measured from the downward vertical. With upward taken as positive, the signed gravitational acceleration is -9.8 m/s². The internal wrist torque acts on the two links with opposite signs, giving generalised torques Q1 = T1 - T2 and Q2 = T2.

With the current parameters and all 100 torque-profile combinations, the best final clubhead speed is approximately 9.92 m/s (decreasing pivot torque and wrist torque delayed until 60% of the simulated swing). Reducing the integration step from 0.001 s to 0.0001 s gives approximately 9.917 m/s with the same winning combination. This is a post-submission correction to the computational model; results need not match the original essay. Earlier notebook versions are preserved in the repository history.

## Scope

This is a mathematical research model, not a validated biomechanical model. It represents the swing using two rigid links and prescribed torques; results are conditional on the model assumptions, parameters and initial conditions.

## Interpreting the torque sweep

The heatmap rows correspond to pivot torque profiles (`T1`) and columns to wrist torque profiles (`T2`). The notebook evaluates the Cartesian product of ten profiles for each joint, using the amplitude dictionaries `A1_values` and `A2_values` and the same initial angles and angular velocities for each run. Delayed profiles switch from zero to their prescribed amplitude at 20%, 40%, 60%, or 80% of the swing duration.

For convergence checks, change `dt`, rerun the simulation cell, and compare both the winning profile pair and its final speed. The delayed inputs have discontinuities, so ordinary fourth-order convergence of RK4 should not be assumed across a switching time. A smaller step or integration split at the switch can help assess sensitivity to numerical treatment. The sweep identifies the best of the sampled profiles, not a global optimum over all possible torque functions.
