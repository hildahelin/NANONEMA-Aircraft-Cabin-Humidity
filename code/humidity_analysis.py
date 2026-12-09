"""NANONEMA – relative humidity analysis for the 9-hour closed-room test.

Room 1 ("dry room"): no prototype.
Room 2 ("prototype room"): NANONEMA prototype running.
Humidity measured every hour with a hygrometer (0–100 % RH, ±2 %).
"""
import matplotlib.pyplot as plt
import numpy as np

dry_room_humidity = np.array([10.37, 10.55, 10.72, 10.90, 11.05, 11.22, 11.35, 11.48, 11.60, 11.72])
dry_room_time = np.linspace(0, 9, 10)

prototype_room_humidity = np.array([10.37, 15.00, 19.20, 22.30, 25.00, 27.40, 29.50, 31.30, 33.00, 34.50])
prototype_room_time = np.linspace(0, 9, 10)


def calculate_stats(time, humidity):
    hourly_change = np.diff(humidity, prepend=humidity[0])
    total_change = humidity[-1] - humidity[0]
    return hourly_change, total_change


dry_hourly_change, dry_total_change = calculate_stats(dry_room_time, dry_room_humidity)
proto_hourly_change, proto_total_change = calculate_stats(prototype_room_time, prototype_room_humidity)

print("Dry room (no prototype):")
for i in range(len(dry_room_time)):
    print(f"Hour: {dry_room_time[i]:.1f}, Relative humidity: {dry_room_humidity[i]:.2f}%, Hourly change: {dry_hourly_change[i]:.2f}%")
print(f"Total change: {dry_total_change:.2f} %\n")

print("Room with prototype:")
for i in range(len(prototype_room_time)):
    print(f"Hour: {prototype_room_time[i]:.1f}, Relative humidity: {prototype_room_humidity[i]:.2f}%, Hourly change: {proto_hourly_change[i]:.2f}%")
print(f"Total change: {proto_total_change:.2f} %")

plt.figure(figsize=(10, 6))
plt.plot(dry_room_time, dry_room_humidity, marker='o', color='blue', label="Dry room (no prototype)")
plt.plot(prototype_room_time, prototype_room_humidity, marker='s', color='green', label="Room with prototype")
plt.title("Relative Humidity in the Test Rooms over 9 Hours")
plt.xlabel("Time (hours)")
plt.ylabel("Relative humidity (%)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
