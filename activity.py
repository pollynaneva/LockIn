import win32gui
import win32process
import psutil
import time
def get_active_window():
    currWindow = win32gui.GetForegroundWindow()
    thread_id, process_id = win32process.GetWindowThreadProcessId(currWindow)
    process = psutil.Process(process_id)
    title = win32gui.GetWindowText(currWindow)
    return process.name(), title
def main():
    print("tracking active window... press ctrl+c to stop.\n")
    while True:
        try:
            app, title = get_active_window()
            print(app, "—", title)
            time.sleep(3)
        except KeyboardInterrupt:
            print("\nexiting...")
            break
        except Exception as e:
            print(f"error: {e}")
            time.sleep(3)

if __name__ == "__main__":
    main()

