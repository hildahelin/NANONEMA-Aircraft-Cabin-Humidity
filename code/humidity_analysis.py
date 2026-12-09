"""NANONEMA – relative humidity analysis for the 9-hour closed-room test.

Room 1 ("Kuru Ortam"): no prototype.
Room 2 ("Prototipin Kullanıldığı Ortam"): NANONEMA prototype running.
Humidity measured every hour with a hygrometer (0–100 % RH, ±2 %).
"""
import matplotlib.pyplot as plt
import numpy as np

aircraft_humidity = np.array([10.37, 10.55, 10.72, 10.90, 11.05, 11.22, 11.35, 11.48, 11.60, 11.72])
aircraft_time = np.linspace(0, 9, 10)

indoor_humidity = np.array([10.37, 15.00, 19.20, 22.30, 25.00, 27.40, 29.50, 31.30, 33.00, 34.50])
indoor_time = np.linspace(0, 9, 10)


def calculate_stats(time, humidity):
    hourly_change = np.diff(humidity, prepend=humidity[0])
    total_change = humidity[-1] - humidity[0]
    return hourly_change, total_change


aircraft_hourly_change, aircraft_total_change = calculate_stats(aircraft_time, aircraft_humidity)
indoor_hourly_change, indoor_total_change = calculate_stats(indoor_time, indoor_humidity)

print("Kuru Ortam Verileri:")
for i in range(len(aircraft_time)):
    print(f"Saat: {aircraft_time[i]:.1f}, Bağıl Nem: {aircraft_humidity[i]:.2f}%, Saatlik Değişim: {aircraft_hourly_change[i]:.2f}%")
print(f"Genel Değişim: {aircraft_total_change:.2f} %\n")

print("Prototipin Kullanıldığı Ortam Verileri:")
for i in range(len(indoor_time)):
    print(f"Saat: {indoor_time[i]:.1f}, Bağıl Nem: {indoor_humidity[i]:.2f}%, Saatlik Değişim: {indoor_hourly_change[i]:.2f}%")
print(f"Genel Değişim: {indoor_total_change:.2f} %")

plt.figure(figsize=(10, 6))
plt.plot(aircraft_time, aircraft_humidity, marker='o', color='blue', label="Kuru Ortamın Bağıl Nemi")
plt.plot(indoor_time, indoor_humidity, marker='s', color='green', label="Prototipin Yerleştirildiği Ortamın Bağıl Nemi")
plt.title("Deney Yapılan Ortamlarda Bağıl Nem Değişimi")
plt.xlabel("Zaman (Saat)")
plt.ylabel("Bağıl Nem (%)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
