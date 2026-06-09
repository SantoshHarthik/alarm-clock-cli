import sys

from scheduler import (
    InvalidAlarmTimeError,
    get_next_alarm_datetime,
    parse_alarm_time,
    wait_until,
)


def print_usage():
    print("Usage: python alarm.py H:MM")
    print("Example: python alarm.py 7:30")


def format_alarm_time(alarm_time):
    return alarm_time.strftime("%Y-%m-%d %H:%M")


def main():
    if len(sys.argv) != 2:
        print_usage()
        return 1

    try:
        hour, minute = parse_alarm_time(sys.argv[1])
        alarm_time = get_next_alarm_datetime(hour, minute)

        print(f"Alarm set for {format_alarm_time(alarm_time)}.")
        print("Press Ctrl+C to cancel.")

        wait_until(alarm_time)
        print("Alarm! Time is up.")
        return 0
    except InvalidAlarmTimeError as error:
        print(f"Invalid alarm time: {error}")
        print_usage()
        return 1
    except KeyboardInterrupt:
        print("\nAlarm cancelled.")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
