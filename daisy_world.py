from matplotlib import pyplot as plt
import numpy as np

BLACK_ALBEDO = .25
WHITE_ALBEDO = .75
DEATH_RATE = 0.3
HEAT_ABSORP_FACT = 20.0
SB_CONSTANT = 5.669E-8
SOLAR_FLUX_CONSTANT = 917.0  
UNCOVERED_ALBEDO = .5

Black_Area = [0.0001]
White_Area = [0.0001]
Uncovered_Area = [1.0 - Black_Area[-1] - White_Area[-1]]
Solar_Luminosity = 0.6
Solar_List = [Solar_Luminosity]
avg_temp_arr = []


while Solar_Luminosity <= 1.7:
    planetary_albedo = (Uncovered_Area[-1] * UNCOVERED_ALBEDO)+(Black_Area[-1] * BLACK_ALBEDO) \
    + (White_Area [-1] * WHITE_ALBEDO)
    Avg_Planet_Temp = ((Solar_Luminosity*SOLAR_FLUX_CONSTANT * (1.0-planetary_albedo)/SB_CONSTANT)**.25)-273
    avg_temp_arr.append(Avg_Planet_Temp)
    Temp_Black_Land = HEAT_ABSORP_FACT*(planetary_albedo-BLACK_ALBEDO)+Avg_Planet_Temp
    Temp_White_Land = HEAT_ABSORP_FACT*(planetary_albedo-WHITE_ALBEDO)+Avg_Planet_Temp

    Black_Growth_fact = 1-.003265*((22.5-Temp_Black_Land)**2) 
    White_Growth_fact = 1-.003265*((22.5-Temp_White_Land)**2)

    T_Dead_Planet = ((Solar_Luminosity * SOLAR_FLUX_CONSTANT*(1.0-.5)/SB_CONSTANT)**.25)-273

    delta_black = Black_Area[-1] * (Uncovered_Area[-1] * Black_Growth_fact - DEATH_RATE) + 0.001
    delta_white = White_Area[-1] * (Uncovered_Area[-1] * White_Growth_fact - DEATH_RATE) + 0.001
    Black_Area.append(Black_Area[-1] + delta_black)
    White_Area.append(White_Area[-1] + delta_white)
    if Black_Area[-1] < 0:
        Black_Area[-1] = 0
    if White_Area[-1] < 0:
        White_Area[-1] = 0

    Uncovered_Area.append(1.0 - Black_Area[-1] - White_Area[-1])
    if Uncovered_Area[-1] < 0:
        Uncovered_Area[-1] = 0

    Solar_List.append(Solar_Luminosity)
    Solar_Luminosity += 0.001

for i in range(len(Uncovered_Area)):
    print(f"Uncovered: {Uncovered_Area[i]}\tBlack: {Black_Area[i]}\tWhite: {White_Area[i]}")

plt.subplot(311)
plt.plot(Solar_List, Uncovered_Area, label="Uncovered")
plt.plot(Solar_List, Black_Area, label="Black")
plt.plot(Solar_List, White_Area, label="White")
plt.xlabel("Solar Luminosity")
plt.ylabel("Area Fraction")
plt.title("Daisyworld Simulation(Area / Solar Luminosity)")
plt.legend()

plt.subplot(313)
plt.plot(Solar_List[1:], avg_temp_arr, label="T")
plt.xlabel("Solar Luminosity")
plt.ylabel("Temp")
plt.title("Daisyworld Simulation(Temp / Solar Luminosity)")
plt.show()


