import numpy as np
import matplotlib.pyplot as plt
import matplotlib.pyplot as plt1
import matplotlib.pyplot as plt2
from datetime import datetime,timezone,timedelta


def temperture_graph(temps,timezone_offset,today_dt,status,city_name):
    tz = timezone(timedelta(seconds=timezone_offset))
    dt_time = datetime.fromtimestamp(today_dt, tz)

    plt.title(f"{city_name} Today's weather: {status}")
    plt.suptitle(f'Date: {dt_time.strftime("%d-%m-%Y")}')
    labels = list(temps.keys())
    values = list(temps.values())
    plt.bar(labels, values, color='darkblue')
    plt.xlabel('Temp Type')
    plt.ylabel('Temperature(°C)')
    return plt.show()


def wind_picture(wind_speed,wind_deg):
    list1 = []
    list1.append(wind_deg)
    theta = np.radians(list1)
    fig = plt1.figure(figsize=(6, 6))
    fig.suptitle('Wind Information', va='bottom')
    ax = fig.add_subplot(111, polar=True)
    ax.hist(theta, bins=16, color='darkblue', edgecolor='gray', alpha=0.8)
    ax.set_theta_zero_location('N')
    ax.set_theta_direction(-1)
    ax.set_title(f'Wind Speed: {wind_speed}')
    return plt1.show()


def sea_grnd_graph(sea_level,grnd_level):
    labels = ['Sea level','Ground level']
    values = [sea_level,grnd_level]
    plt.bar(labels, values, color=['darkblue','darkorange'])
    for i, v in enumerate(values):
        plt.text(i, v + 1, str(v), ha='center', va='bottom')
    plt2.ylim(0, max(values) + 20)  # 留出空间给数值标注
    plt2.title(f'Sea&Ground Level')
    plt2.ylabel('Pressure (hPa)')
    return plt2.show()