import numpy as np
import matplotlib.pyplot as plt


G = 6.67430e-11  # Гравитационная постоянная, м^3 кг^-1 с^-2
M_PLANET = 5.972e24  # Масса планеты (Земля), кг
R_PLANET = 6371e3  # Радиус планеты (Земля), м

H1 = 200e3  # Высота низкой круговой орбиты (НКО), м
H2 = 35786e3  # Высота высокой круговой орбиты (геостационарная), м

T_ASCENT = 600  # Время выхода на НКО, с
T_ORBIT1_DURATION = 2000  # Время нахождения на НКО перед маневром, с

# Радиусы орбит от центра планеты
r1 = R_PLANET + H1
r2 = R_PLANET + H2

# Скорости на круговых орбитах
v_circ1 = np.sqrt(G * M_PLANET / r1)
v_circ2 = np.sqrt(G * M_PLANET / r2)

# Параметры Гомановского перехода
a = (r1 + r2) / 2  # Большая полуось переходного эллипса
v_p = np.sqrt(G * M_PLANET * (2 / r1 - 1 / a))  # Скорость в перигее эллипса
v_a = np.sqrt(G * M_PLANET * (2 / r2 - 1 / a))  # Скорость в апогее эллипса

delta_v1 = v_p - v_circ1  # Первый импульс
delta_v2 = v_circ2 - v_a  # Второй импульс

t_transfer = np.pi * np.sqrt(a**3 / (G * M_PLANET))  # Время перелета

time = []
velocity = []

# Этап 1: Взлет и выход на НКО
t_ascent_points = np.linspace(0, T_ASCENT, 100)
v_ascent_points = np.linspace(0, v_circ1, 100)
time.extend(t_ascent_points)
velocity.extend(v_ascent_points)

# Участок нахождения на НКО
t_orbit1_start = T_ASCENT
t_orbit1_end = t_orbit1_start + T_ORBIT1_DURATION
time.extend([t_orbit1_start, t_orbit1_end])
velocity.extend([v_circ1, v_circ1])

# Этап 2: Гомановский переход
# Первый импульс
t_burn1_time = t_orbit1_end
time.append(t_burn1_time)
velocity.append(v_p)

# Полет по эллиптической орбите (скорость падает)
t_transfer_start = t_burn1_time
t_transfer_end = t_transfer_start + t_transfer
t_transfer_points = np.linspace(t_transfer_start, t_transfer_end, 200)
# Моделируем изменение радиуса для расчета скорости
theta = np.linspace(0, np.pi, 200)
r_transfer = (
    a * (1 - ((a - r1) / a) ** 2) / (1 + ((a - r1) / a) * np.cos(theta))
)
v_transfer_points = np.sqrt(G * M_PLANET * (2 / r_transfer - 1 / a))

time.extend(t_transfer_points)
velocity.extend(v_transfer_points)


# Второй импульс
t_burn2_time = t_transfer_end
time.append(t_burn2_time)
velocity.append(v_circ2)

# Этап 3: Нахождение на ВКО
t_orbit2_start = t_burn2_time
t_orbit2_end = t_orbit2_start + T_ORBIT1_DURATION
time.extend([t_orbit2_start, t_orbit2_end])
velocity.extend([v_circ2, v_circ2])


plt.style.use("seaborn-v0_8-whitegrid")
fig, ax = plt.subplots(figsize=(14, 8))

ax.plot(
    np.array(time) / 3600,
    np.array(velocity) / 1000,
    label="Модуль скорости аппарата",
)

ax.axvline(
    x=T_ASCENT / 3600,
    color="r",
    linestyle="--",
    label=f"Выход на НКО (h={H1/1000:.0f} км)",
)
ax.axvline(
    x=t_burn1_time / 3600,
    color="g",
    linestyle="--",
    label=f"ΔV1 = {delta_v1:.0f} м/с",
)
ax.axvline(
    x=t_burn2_time / 3600,
    color="b",
    linestyle="--",
    label=f"ΔV2 = {delta_v2:.0f} м/с",
)

ax.set_title(
    "Моделирование скорости при выходе на орбиту и Гомановском переходе",
    fontsize=16,
)
ax.set_xlabel("Время, часы", fontsize=12)
ax.set_ylabel("Скорость, км/с", fontsize=12)
ax.legend(fontsize=10)
ax.grid(True, which="both", linestyle="-", linewidth=0.5)

plt.show()

print(f"Скорость на НКО (h={H1/1000:.0f} км): {v_circ1/1000:.2f} км/с")
print(f"Скорость на ВКО (h={H2/1000:.0f} км): {v_circ2/1000:.2f} км/с")
print("-" * 30)
print("Параметры Гомановского перехода:")
print(f"  Первый импульс (ΔV1): {delta_v1:.2f} м/с")
print(f"  Второй импульс (ΔV2): {delta_v2:.2f} м/с")
print(f"  Время перелета: {t_transfer/3600:.2f} часов")
