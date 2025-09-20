def main():
    timing = convert(input('What time is it? '))
    if 7.0 <= timing <= 8.0:
        print('Breakfast time')
    elif 12.0 <= timing <= 13.0:
        print('Lunch time')
    elif 18.0 <= timing <= 19.0:
        print('Dinner time')
    else:
        return


def convert(time):
    hours, minutes = time.split(':')
    
    hours = float(hours)
    minutes = float(minutes) / 60
    
    return hours + minutes

main()
