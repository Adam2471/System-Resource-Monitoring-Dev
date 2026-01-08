from PySide6.QtCharts import (
    QChart,
    QChartView,
    QLineSeries,
    QValueAxis
)
from PySide6.QtGui import QPainter
from PySide6.QtCore import Qt


class RealtimeChart(QChartView):
    def __init__(self, title, max_points=60):
        self.series = QLineSeries()
        self.series.setName(title)

        self.chart = QChart()
        self.chart.addSeries(self.series)
        self.chart.setTitle(title)
        self.chart.legend().hide()

        self.axis_x = QValueAxis()
        self.axis_x.setRange(0, max_points)
        self.axis_x.setLabelFormat("%d")

        self.axis_y = QValueAxis()
        self.axis_y.setRange(0, 100)
        self.axis_y.setLabelFormat("%d %%")

        self.chart.addAxis(self.axis_x, Qt.AlignBottom)
        self.chart.addAxis(self.axis_y, Qt.AlignLeft)

        self.series.attachAxis(self.axis_x)
        self.series.attachAxis(self.axis_y)

        super().__init__(self.chart)

        self.setRenderHint(QPainter.Antialiasing)

        self.max_points = max_points
        self.x = 0

        self.setToolTip("Grafik penggunaan 60 detik terakhir (real-time)")


    def add_point(self, value):
        self.series.append(self.x, value)
        self.x += 1

        if self.series.count() > self.max_points:
            self.series.remove(0)

        self.axis_x.setRange(max(0, self.x - self.max_points), self.x)
