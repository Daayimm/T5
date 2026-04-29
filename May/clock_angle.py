"""Given a string s represents time in 24-hour format ("HH:MM"), 
    determine the minimum angle between the hour and minute hands of an analog clock
    """
    



def angleClock(s):
    
    s = s.split(":")
    hour = int(s[0])
    minute = int(s[1])
    
    hour_angle = (hour * 30) + (minute * 0.5)
    minute_angle = minute * 6
    
    diff = abs(hour_angle - minute_angle)
    return min(360-diff,diff)  
print(angleClock("06:00"))
print(angleClock("06:30"))
print(angleClock("00:00"))
print(angleClock("11:59"))
print(angleClock("09:00"))