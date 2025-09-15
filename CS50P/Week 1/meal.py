def main():
    ...
    c_time = input("What time is it? ")

    # hours, minutes = time.split(":")
    time = convert(c_time)

    msg = m_time(time)

    print(msg)

def m_time(time):
    if time >= 7 and time <=8:
        return "Breakfast Time"
    elif time >= 12 and time <= 13:
        return "Lunch Time"
    elif time >= 18 and time <= 19:
        return "Dinner Time"
    else:
        return "Not Time to eat :("

def convert(time):
    ...
    hours, minutes = time.split(":")

    n_minutes = float(minutes) / 60

    return float(hours) + n_minutes

if __name__ == "__main__":
    main()
