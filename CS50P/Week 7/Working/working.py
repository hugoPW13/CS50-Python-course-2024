import re

def main():
    print(convert(input("Hours: ")))

def convert(s):
    # Regular expression to match time in formats with hours and minutes (optional)
    time_pattern = r'(\d{1,2})(?::(\d{2}))? (AM|PM)'

    # Match the "start" and "end" times with the 'to' in between
    match = re.match(rf'^{time_pattern} to {time_pattern}$', s.strip())

    if not match:
        raise ValueError("Invalid time format")

    # Extract start and end times
    start_hour, start_minute, start_period = match.group(1, 2, 3)
    end_hour, end_minute, end_period = match.group(4, 5, 6)

    # Convert hours and minutes
    start_hour, start_minute = convert_time(start_hour, start_minute, start_period)
    end_hour, end_minute = convert_time(end_hour, end_minute, end_period)

    # Format the output to match 24-hour format (HH:MM)
    return f"{start_hour:02}:{start_minute:02} to {end_hour:02}:{end_minute:02}"

def convert_time(hour, minute, period):
    # Convert hour and minute based on AM/PM
    hour = int(hour)
    minute = int(minute or 0)  # If minute is None, default to 0

    if period == "AM":
        if hour == 12:
            hour = 0  # 12:00 AM is 00:00 in 24-hour format
    elif period == "PM":
        if hour != 12:
            hour += 12  # Convert PM times to 24-hour format

    # Check for invalid minute values
    if minute >= 60:
        raise ValueError("Invalid minute value")

    return hour, minute

if __name__ == "__main__":
    main()
