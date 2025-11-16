# %%
import matplotlib.pyplot as plt

# %% 
program_steps = [1,2,3,4]
ramp_rate = [60,194,60,500] # °C per hour
target_temp = [121,1148,1204,1148]

# Calculate the time it takes to reach each target temperature at the given ramp rate
time_to_target = [] # hours
current_temp = 10  # Starting temperature
for rate, target in zip(ramp_rate, target_temp):
    time = abs(target - current_temp) / rate  # time in hours
    time_to_target.append(time)
    current_temp = target

print("Time to target (hours):", time_to_target)

# Calculate cumulative time for each step
cumulative_time = []
total_time = 0
for t in time_to_target:
    total_time += t
    cumulative_time.append(total_time)  

# Plot results with time on the x-axis and temperature on the y-axis
plt.figure(figsize=(10, 6))
plt.step(cumulative_time, target_temp, where='post', marker='o')
plt.title('Kiln Program Plot')
plt.xlabel('Time (seconds)')
plt.ylabel('Temperature (°C)')
plt.grid(True)
plt.show()

# %% 

# %% 

# %% 

# %% 

# %% 