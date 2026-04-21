import math
def smart_taxi_fare(car_type: int, start_hour: int, km: float, wait_minutes: int) -> int:
    if car_type == 4:
        fare = 11000
    elif car_type == 7:
        fare = 12000
    else:
        return 0  
    if km > 0.8:
        if car_type == 4:
            if km <= 20:
                fare += (km - 0.8) * 13000
            else:
                fare += (20 - 0.8) * 13000 + (km - 20) * 10500
        elif car_type == 7:
            if km <= 20:
                fare += (km - 0.8) * 14000
            else:
                fare += (20 - 0.8) * 14000 + (km - 20) * 12000
    wait_fee = 0
    if wait_minutes > 5:
        blocks = math.ceil((wait_minutes - 5) / 5)
        wait_fee = blocks * 2000
    temp_total = fare + wait_fee
    is_night = (start_hour >= 22 or start_hour <= 5)
    if is_night:
        temp_total *= 1.20
    if km > 30 and not is_night:
        temp_total *= 0.90    
    if temp_total < 50000 and km > 5:
        temp_total = 50000
    return int(temp_total)