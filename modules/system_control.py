import os
import platform
import subprocess

def shutdown_pc():
    """Shuts down the computer based on the operating system."""
    system = platform.system()
    try:
        if system == "Windows":
            print("Executing Windows shutdown...")
            subprocess.run(["shutdown", "/s", "/t", "1"], check=True)
        elif system == "Darwin":  # macOS
            print("Executing macOS shutdown...")
            subprocess.run(["osascript", "-e", 'tell app "System Events" to shut down'], check=True)
        elif system == "Linux":
            print("Executing Linux shutdown...")
            # This may require passwordless sudo configuration for the 'shutdown' command.
            subprocess.run(["sudo", "shutdown", "-h", "now"], check=True)
        else:
            print(f"Unsupported OS for shutdown: {system}")
            return False
        return True
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        print(f"Error during shutdown on {system}: {e}")
        return False

def restart_pc():
    """Restarts the computer based on the operating system."""
    system = platform.system()
    try:
        if system == "Windows":
            print("Executing Windows restart...")
            subprocess.run(["shutdown", "/r", "/t", "1"], check=True)
        elif system == "Darwin":  # macOS
            print("Executing macOS restart...")
            subprocess.run(["osascript", "-e", 'tell app "System Events" to restart'], check=True)
        elif system == "Linux":
            print("Executing Linux restart...")
            # This may require passwordless sudo configuration for the 'shutdown' command.
            subprocess.run(["sudo", "shutdown", "-r", "now"], check=True)
        else:
            print(f"Unsupported OS for restart: {system}")
            return False
        return True
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        print(f"Error during restart on {system}: {e}")
        return False

def sleep_pc():
    """Puts the computer to sleep based on the operating system."""
    system = platform.system()
    try:
        if system == "Windows":
            print("Executing Windows sleep...")
            # This command puts the computer into hibernation/sleep.
            subprocess.run(["rundll32.exe", "powrprof.dll,SetSuspendState", "0,1,0"], check=True)
        elif system == "Darwin":  # macOS
            print("Executing macOS sleep...")
            subprocess.run(["pmset", "sleepnow"], check=True)
        elif system == "Linux":
            print("Executing Linux sleep...")
            # This may require permissions.
            subprocess.run(["systemctl", "suspend"], check=True)
        else:
            print(f"Unsupported OS for sleep: {system}")
            return False
        return True
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        print(f"Error during sleep on {system}: {e}")
        return False
