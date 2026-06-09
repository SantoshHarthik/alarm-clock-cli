from datetime import datetime, timedelta
from time import sleep


class InvalidAlarmTimeError(ValueError):
    """Raised when the alarm time input is not valid."""


def parse_alarm_time(value):
    """Parse H:MM or HH:MM input into hour and minute integers."""
    if not value or ":" not in value:
        raise InvalidAlarmTimeError("Use H:MM or HH:MM format, such as 7:30 or 07:30.")

    parts = value.split(":")
    if len(parts) != 2:
        raise InvalidAlarmTimeError("Use H:MM or HH:MM format, such as 7:30 or 07:30.")

    hour_text, minute_text = parts
    if not hour_text.isdigit() or not minute_text.isdigit():
        raise InvalidAlarmTimeError("Hour and minute must be numbers.")

    if len(hour_text) not in (1, 2) or len(minute_text) != 2:
        raise InvalidAlarmTimeError("Use H:MM or HH:MM format, such as 7:30 or 07:30.")

    hour = int(hour_text)
    minute = int(minute_text)

    if hour < 0 or hour > 23:
        raise InvalidAlarmTimeError("Hour must be between 0 and 23.")
    if minute < 0 or minute > 59:
        raise InvalidAlarmTimeError("Minute must be between 0 and 59.")

    return hour, minute


def get_next_alarm_datetime(hour, minute, now=None):
    """Return the next local datetime for the requested alarm time."""
    if now is None:
        now = datetime.now()

    alarm_time = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
    if alarm_time <= now:
        alarm_time += timedelta(days=1)

    return alarm_time


def seconds_until(alarm_time, now=None):
    """Return the non-negative number of seconds until alarm_time."""
    if now is None:
        now = datetime.now()

    seconds = (alarm_time - now).total_seconds()
    return max(0, seconds)


def wait_until(alarm_time):
    """Block until the provided alarm datetime is reached."""
    sleep(seconds_until(alarm_time))
