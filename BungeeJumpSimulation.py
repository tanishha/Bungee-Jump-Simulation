import matplotlib.pyplot as plt
import matplotlib.animation as animation

spring_constant = 2.5
air_resistance = 1.2
gravity = 32
cord_length = 90
bridge_height = 240
time_step = 0.1
safe_velocity = 40
max_time = 600

def simulate_jump(weight_lbs):
    position = bridge_height 
    velocity = 0
    time = 0
    positions = [position]
    times = [time]
    mass = weight_lbs / gravity

    while position > 0 and time <= max_time:
        force_gravity = weight_lbs
        force_air_resistance = air_resistance * velocity * (-1 if velocity > 0 else 1 if velocity < 0 else 0)

        if position > bridge_height - cord_length:
            acceleration = (force_gravity + force_air_resistance) / mass
        else:
            stretch = bridge_height - cord_length - position
            spring_force = spring_constant * stretch
            acceleration = (force_gravity + force_air_resistance - spring_force) / mass

        velocity += acceleration * time_step
        position -= velocity * time_step  
        time += time_step

        positions.append(position)
        times.append(time)

    return positions, times

results = []
num_jumpers = int(input("Enter number of jumpers: "))
weights = [float(input(f"\nEnter weight for jumper #{i+1} (lbs): ")) for i in range(num_jumpers)]

for i, weight in enumerate(weights):
    positions, times = simulate_jump(weight)
    final_position = positions[-1]
    final_velocity = (positions[-2] - positions[-1]) / time_step

    if times[-1] >= max_time:
        status = "Still in air"
        message = "The jumper did not reach the ground within 10 minutes so it survived."
    elif abs(final_velocity) <= safe_velocity:
        status = "Survived"
        message = "The jumper hit the ground at a safe speed and survived."
    else:
        status = "Did not survive"
        message = f"The jumper hit the ground at {times[-1]:.1f} seconds with {final_velocity:.2f} ft/s."

    results.append({
        "Jumper": i + 1,
        "Weight": int(weight),
        "Status": status,
        "Height Fallen": f"{bridge_height - final_position:.1f} ft",
        "Final Velocity": f"{final_velocity:.2f} ft/s",
        "Message": message
    })

print("\nJump Summary:\n")
print(f"{'Jumper':<8}{'Weight':<10}{'Status':<20}{'Height Fallen':<18}{'Final Velocity':<18}Message")
print("-" * 95)

for r in results:
    print(f"{r['Jumper']:<8}{r['Weight']:<10}{r['Status']:<20}{r['Height Fallen']:<18}{r['Final Velocity']:<18}{r['Message']}")

for i, weight in enumerate(weights):
    fig, ax = plt.subplots()
    ax.set_xlim(-50, 50)
    ax.set_ylim(0, bridge_height + 50)
    ax.axis('off')
    ax.set_title(f"Bungee Jump Simulation - Jumper {i+1} with weight {results[i]['Weight']} pounds \n{results[i]['Message']}")

    head, = ax.plot([], [], 'ko', markersize=12)
    torso, = ax.plot([], [], 'k-', linewidth=4)
    left_arm, = ax.plot([], [], 'k-', linewidth=3)
    right_arm, = ax.plot([], [], 'k-', linewidth=3)
    left_leg, = ax.plot([], [], 'k-', linewidth=3)
    right_leg, = ax.plot([], [], 'k-', linewidth=3)
    cord, = ax.plot([], [], 'k--', linewidth=1)

    positions, times = simulate_jump(weight)
    frames = len(positions)
    interval = 5000 / frames

    def animate(frame, positions=positions):
        x_pos = 0
        y_pos = positions[frame]
        if y_pos <= 0:
            y_pos = 0
            torso.set_data([x_pos, x_pos + 10], [y_pos, y_pos])
            head.set_data(x_pos + 12, y_pos)
            left_arm.set_data([], [])
            right_arm.set_data([], [])
            left_leg.set_data([], [])
            right_leg.set_data([], [])
            cord.set_data([x_pos, x_pos], [bridge_height, y_pos])
        else:
            head.set_data(x_pos, y_pos)
            torso.set_data([x_pos, x_pos], [y_pos - 5, y_pos - 15])
            left_arm.set_data([x_pos, x_pos - 5], [y_pos - 7, y_pos - 10])
            right_arm.set_data([x_pos, x_pos + 5], [y_pos - 7, y_pos - 10])
            left_leg.set_data([x_pos, x_pos - 3], [y_pos - 15, y_pos - 25])
            right_leg.set_data([x_pos, x_pos + 3], [y_pos - 15, y_pos - 25])
            cord.set_data([x_pos, x_pos], [bridge_height, y_pos])

        return head, torso, left_arm, right_arm, left_leg, right_leg, cord

    ani = animation.FuncAnimation(fig, animate, frames=frames, interval=interval, blit=True, repeat=False)

    plt.show()
