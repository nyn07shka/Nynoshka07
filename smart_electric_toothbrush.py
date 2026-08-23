import time
def smart_electric_toothbrush():
    print("--- Smart Electric Toothbrush Agent ---")

    time_elapsed = 0
    brushing_time = 10
    pressure_time= [2,6]

    while time_elapsed < brushing_time:
        time_elapsed += 2
        if time_elapsed in pressure_time:
            too_much_pressure = True
        else:
            too_much_pressure = False

        if too_much_pressure:
            print(f"Time: {time_elapsed}s -> [SENSOR] High Pressure! [ACTUATOR] Pulsing vibration & Red LED ON.")
        else:
            print(f"Time: {time_elapsed}s -> [SENSOR] Normal pressure. [ACTUATOR] Normal cleaning vibration.")

        time.sleep(0.5) 

    print("\nToothbrush: 2 minutes reached. Auto-shutoff activated.")

if __name__ == "__main__":
    smart_electric_toothbrush()
