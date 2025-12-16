# Не рабочий не выводит график пустое окно
import sys
import pandas as pd
import plotly.graph_objects as go
from PyQt5.QtWidgets import QApplication, QMainWindow
from PyQt5.QtWebEngineWidgets import QWebEngineView

class PlotlyWindow(QMainWindow):
    def __init__(self, html):
        super().__init__()
        self.setWindowTitle('График SBER')
        self.setGeometry(100, 100, 1200, 800)

        browser = QWebEngineView()
        browser.setHtml(html)

        self.setCentralWidget(browser)

def create_plot():
    # Загружаем данные
    df = pd.read_csv("SBER_250818_251216.csv", sep=';')
    df.columns = [col.strip().strip('<>') for col in df.columns]
    df['DATETIME'] = pd.to_datetime(
        df['DATE'].astype(str).str.zfill(6) + df['TIME'].astype(str).str.zfill(6),
        format='%d%m%y%H%M%S'
    )
    df.sort_values('DATETIME', inplace=True)

    # График
    fig = go.Figure(data=[
        go.Candlestick(
            x=df['DATETIME'],
            open=df['OPEN'],
            high=df['HIGH'],
            low=df['LOW'],
            close=df['CLOSE'],
            name='SBER'
        )
    ])

    fig.update_layout(
        title='Котировки SBER',
        xaxis_title='Время',
        yaxis_title='Цена',
        xaxis_rangeslider_visible=True,
        template='plotly_dark'
    )

    # ВСТРАИВАЕМ plotly.js внутрь HTML
    return fig.to_html(include_plotlyjs='embed')

# Приложение PyQt
app = QApplication(sys.argv)

html = create_plot()
mainWin = PlotlyWindow(html)
mainWin.show()

sys.exit(app.exec_())