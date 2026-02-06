# Bungee Jump Simulation

A physics-based bungee jumping simulator with real-time visualization and statistical analysis. This project demonstrates the application of data visualization principles to model and analyze the dynamics of bungee jumping under various conditions.

## Overview

This is a final project for the Data Visualization course at the University of Louisville. The simulator models the physics of bungee jumping by considering factors such as gravitational force, air resistance, and the elastic properties of the bungee cord.

## Features

- **Physics Simulation**: Accurate modeling of bungee jump mechanics including:
  - Gravitational force
  - Air resistance
  - Spring force from bungee cord stretch
  - Dynamic velocity and position calculations

- **Multiple Jumpers**: Analyze and compare jumps from multiple participants with different weights

- **Survival Analysis**: Determines jumper outcomes based on:
  - Safe velocity threshold (≤ 40 ft/s)
  - Time constraints (max 10 minutes)
  - Impact distance

- **Data Visualization**: 
  - Summary table showing results for all jumpers
  - Animated stick figure visualization of each jump
  - Real-time position tracking from bridge to ground

- **Interactive Results**: Comprehensive jump statistics including:
  - Jumper weight
  - Final status (Survived/Did not survive/Still in air)
  - Height fallen
  - Final velocity
  - Detailed messages

## Project Parameters

| Parameter | Value | Description |
|-----------|-------|-------------|
| Spring Constant | 2.5 | Rate of bungee cord elasticity |
| Air Resistance | 1.2 | Drag coefficient |
| Gravity | 32 ft/s² | Gravitational acceleration |
| Cord Length | 90 ft | Length of bungee cord when slack |
| Bridge Height | 240 ft | Starting height for jump |
| Time Step | 0.1 s | Simulation increment |
| Safe Velocity | 40 ft/s | Maximum safe landing velocity |
| Max Time | 600 s | Maximum simulation time |

### Input

The program will prompt you to:
1. Enter the number of jumpers
2. Enter the weight (in pounds) for each jumper

### Output

The program generates:
1. **Console Output**: A formatted table showing:
   - Jumper number
   - Weight
   - Survival status
   - Height fallen
   - Final velocity
   - Outcome message

2. **Animated Visualization**: For each jumper:
   - Stick figure animation showing the jump motion
   - Real-time cord visualization
   - Jump outcome message displayed in the title

## Physics Model

The simulation uses the following equations of motion:

- **Without cord stretch**: `a = (F_gravity + F_air_resistance) / mass`
- **With cord stretch**: `a = (F_gravity + F_air_resistance - F_spring) / mass`

Where:
- `F_gravity = weight`
- `F_air_resistance = air_resistance × velocity`
- `F_spring = spring_constant × stretch`

Position and velocity are updated each time step using:
- `velocity += acceleration × time_step`
- `position -= velocity × time_step`

## Survival Criteria

A jumper **survives** if:
- The final velocity at ground impact is ≤ 40 ft/s, OR
- The jumper remains in the air for the full 10-minute simulation window

A jumper **does not survive** if:
- The final velocity at ground impact exceeds 40 ft/s
