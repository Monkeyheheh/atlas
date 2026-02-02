import threading
import time


def task_schedule(func, delay):
    """Schedule a function to run after delay seconds."""
    def run():
        time.sleep(delay)
        func()
    
    thread = threading.Thread(target=run)
    thread.daemon = True
    thread.start()
    return thread