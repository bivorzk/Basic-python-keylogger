import keyboard as kb
import json

def on_key_event(event):
    print(f"Key: {event.name}, Event Type: {event.event_type}, Time: {event.time}")

with open("key_events.json", "a") as log_file:
    def log_key_event(event):
        data = {"key": event.name, "event_type": event.event_type, "time": event.time}
        log_file.write(json.dumps(data) + "\n")
    kb.hook(log_key_event)
    kb.wait()  