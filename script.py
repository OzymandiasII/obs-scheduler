import time
import datetime
import os
from dotenv import load_dotenv
import obsws_python as obs

load_dotenv()

# Get variables
OBS_HOST = os.getenv("OBS_HOST", "localhost")
OBS_PORT = os.getenv("OBS_PORT", "4455")
OBS_PASSWORD = os.getenv("OBS_PASSWORD")

# Schedule Configuration (ISO Format)
SCHEDULED_EVENTS = [
    {"action": "StartStream", "time": "2026-02-15T20:27:00-07:00"},
    {"action": "StopStream",  "time": "2026-02-15T21:50:00-07:00"},
]

class StreamController:
    def __init__(self):
        self.connect()

    def connect(self):
        try:
            self.client = obs.ReqClient(host=OBS_HOST, port=OBS_PORT, password=OBS_PASSWORD)
            print(f"Connected to OBS at {OBS_HOST}:{OBS_PORT}")
        except Exception as e:
            print(f"Failed to connect to OBS: {e}")
            self.client = None

    def ensure_connection(self):
        """Re-establishes connection if it dropped"""
        if self.client is None:
            print("Connection lost or not established. Retrying...")
            self.connect()

    def start_stream(self):
        self.ensure_connection()
        if self.client:
            try:
                print(f"Attempting to START stream at {datetime.datetime.now().replace(microsecond=0)}")
                self.client.start_stream()
            except Exception as e:
                print(f"Error starting stream: {e}")
                self.client = None # Reset client so we try to reconnect next time

    def stop_stream(self):
        self.ensure_connection()
        if self.client:
            try:
                print(f"Attempting to STOP stream at {datetime.datetime.now().replace(microsecond=0)}")
                self.client.stop_stream()
            except Exception as e:
                print(f"Error stopping stream: {e}")
                self.client = None

def main():
    print("Starting OBS Scheduler...")
    
    controller = StreamController()
    
    # We use this to track the last time we fired an action to prevent 
    # firing the same event within a 1-second window.
    last_triggered_time = 0

    while True:
        # Get current time with timezone info
        now = datetime.datetime.now().astimezone()

        for event in SCHEDULED_EVENTS:
            try:
                event_time = datetime.datetime.fromisoformat(event["time"])
                diff = (now - event_time).total_seconds()
                
                # If we are within the target second...
                if 0 <= diff < 1:
                    if time.time() - last_triggered_time > 2: 
                        
                        if event["action"] == "StartStream":
                            controller.start_stream()
                        elif event["action"] == "StopStream":
                            controller.stop_stream()
                        
                        # Mark that we just fired something
                        last_triggered_time = time.time()
                        print(f"Event executed: {event['action']} at {event_time}")

            except ValueError:
                print(f"Invalid date format in config: {event['time']}")

        # Sleep briefly to save CPU
        time.sleep(0.1)

if __name__ == "__main__":
    main()