import random
import time
from datetime import datetime

from supabase_config import supabase


def generate_temperature():
    """Generate a random temperature between 20°C and 40°C."""
    return round(random.uniform(20, 40), 1)


print("Temperature Sensor Started...")
print("Press Ctrl + C to stop.\n")

try:
    while True:
        temperature = generate_temperature()
        now = datetime.now()

        data = {
            "temperature": temperature,
            "created_at": now.isoformat()
        }

        response = supabase.table("temperature_readings").insert(data).execute()

        if response.data:
            print(
                f"Temperature: {temperature}°C | "
                f"Time: {now.strftime('%Y-%m-%d %H:%M:%S')} | "
                f"Uploaded Successfully"
            )
        else:
            print("Upload failed.")

        time.sleep(5)

except KeyboardInterrupt:
    print("\nTemperature Sensor Stopped.")