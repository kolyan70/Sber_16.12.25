import pandas as pd
import mplfinance as mpf
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# Чтение файла с правильным разделителем
df = pd.read_csv("SBER_250818_251216.csv", sep=';')

# Очистка названий столбцов от < > и приведение к верхнему регистру
df.columns = [col.strip().strip('<>').upper() for col in df.columns]

# Объединение DATE и TIME в формат datetime
df['DATETIME'] = pd.to_datetime(
    df['DATE'].astype(str).str.zfill(6) + df['TIME'].astype(str).str.zfill(6),
    format='%d%m%y%H%M%S'
)
df.set_index('DATETIME', inplace=True)

# Приводим имена колонок под формат mplfinance
df = df.rename(columns={
    'OPEN': 'Open',
    'HIGH': 'High',
    'LOW': 'Low',
    'CLOSE': 'Close',
    'VOL': 'Volume'
})

df = df[['Open', 'High', 'Low', 'Close', 'Volume']]
df.sort_index(inplace=True)

# Окно отображения свечей
window = 50

# Создаем фигуру и два подграфика
fig = plt.figure(figsize=(10, 6))
ax_main = fig.add_axes([0.05, 0.3, 0.9, 0.6])   # основная ось (свечи)
ax_vol = fig.add_axes([0.05, 0.1, 0.9, 0.2])    # нижняя ось (объём)

# Убираем подписи на оси объёма, чтобы красиво было
ax_vol.set_xticks([])

# Функция обновления графика
def animate(i):
    ax_main.clear()
    ax_vol.clear()

    data = df.iloc[max(0, i - window):i + 1]

    mpf.plot(
        data,
        type='candle',
        ax=ax_main,
        volume=ax_vol,
        style='charles',
        show_nontrading=True
    )

# Запуск анимации
ani = animation.FuncAnimation(fig, animate, frames=len(df), interval=100, repeat=False)

plt.show()