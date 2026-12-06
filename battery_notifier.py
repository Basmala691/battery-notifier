import psutil
import time
from winotify import Notification , audio


full=100
low = 30
critical = 10
check_interval = 60  # in seconds


def notify(title , message , sound): 
    notification = Notification( app_id="Battery Notifier",title=title,msg=message)
    notification.set_audio(sound,loop=False)
    notification.show()


def main():
    low_notified = False
    critical_notified = False
    full_notified = False
    while True:
        battery = psutil.sensors_battery()
        percent = battery.percent
        plugged = battery.power_plugged


        if not plugged:
            full_notified = False 
            if percent <= critical and not critical_notified:
             notify("Critical Battery Level", f"{percent}% left! Plug it now." , audio.Reminder)
             critical_notified = True

            
            elif percent <= low and not low_notified:
             notify("Low Battery Level", f"{percent}% battery remaining!" , audio.Default)
             low_notified = True
             critical_notified = False
            

        else :
            low_notified = False
            critical_notified = False
            if percent >= full and not full_notified:
                notify("Battery Full", "Battery is fully charged!" , audio.Mail)
                full_notified = True

        time.sleep(check_interval)


if __name__ == "__main__":
    try:
     main()
    except KeyboardInterrupt:
        print("Battery notifier stopped.")



