import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLabel, QPushButton, QTabWidget, QLineEdit, 
                             QGridLayout)
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QFont

class TimerStopwatch(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        
        self.stopwatch_running = False
        self.stopwatch_elapsed = 0
        
        self.timer_running = False
        self.timer_remaining = 0
        
        self.update_timer = QTimer()
        self.update_timer.timeout.connect(self.update_stopwatch)
        
        self.timer_timer = QTimer()
        self.timer_timer.timeout.connect(self.update_timer_countdown)
    
    def initUI(self):
        self.setWindowTitle('Таймер и Секундомер')
        self.setGeometry(200, 200, 350, 300)
        self.setFixedSize(350, 300)
        
        tabs = QTabWidget()
        
        stopwatch_tab = self.create_stopwatch_tab()
        timer_tab = self.create_timer_tab()
        
        tabs.addTab(stopwatch_tab, "Секундомер")
        tabs.addTab(timer_tab, "Таймер")
        
        layout = QVBoxLayout()
        layout.addWidget(tabs)
        self.setLayout(layout)
    
    def create_stopwatch_tab(self):
        widget = QWidget()
        layout = QVBoxLayout()
        
        self.stopwatch_display = QLabel('00:00:00')
        self.stopwatch_display.setFont(QFont('Arial', 30, QFont.Bold))
        self.stopwatch_display.setStyleSheet('''
            QLabel {
                color: #2E86AB;
                background-color: #F0F0F0;
                border: 2px solid gray;
                border-radius: 10px;
                padding: 15px;
            }
        ''')
        self.stopwatch_display.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.stopwatch_display)
        
        btn_layout = QHBoxLayout()
        
        self.start_stop_btn = QPushButton('Старт')
        self.start_stop_btn.setStyleSheet('''
            QPushButton {
                background-color: #4CAF50;
                color: white;
                font-size: 14px;
                padding: 8px;
                border: none;
                border-radius: 5px;
            }
        ''')
        self.start_stop_btn.clicked.connect(self.toggle_stopwatch)
        btn_layout.addWidget(self.start_stop_btn)
        
        self.reset_btn = QPushButton('Сброс')
        self.reset_btn.setStyleSheet('''
            QPushButton {
                background-color: #F44336;
                color: white;
                font-size: 14px;
                padding: 8px;
                border: none;
                border-radius: 5px;
            }
        ''')
        self.reset_btn.clicked.connect(self.reset_stopwatch)
        btn_layout.addWidget(self.reset_btn)
        
        layout.addLayout(btn_layout)
        widget.setLayout(layout)
        return widget
    
    def create_timer_tab(self):
        widget = QWidget()
        layout = QVBoxLayout()
        
        self.timer_display = QLabel('00:00:00')
        self.timer_display.setFont(QFont('Arial', 30, QFont.Bold))
        self.timer_display.setStyleSheet('''
            QLabel {
                color: #D32F2F;
                background-color: #FFEBEE;
                border: 2px solid gray;
                border-radius: 10px;
                padding: 15px;
            }
        ''')
        self.timer_display.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.timer_display)
        
        input_layout = QGridLayout()
        
        input_layout.addWidget(QLabel('Часы:'), 0, 0)
        self.hours_input = QLineEdit('0')
        self.hours_input.setMaxLength(2)
        self.hours_input.setStyleSheet('font-size: 14px; padding: 5px;')
        input_layout.addWidget(self.hours_input, 0, 1)
        
        input_layout.addWidget(QLabel('Минуты:'), 1, 0)
        self.minutes_input = QLineEdit('0')
        self.minutes_input.setMaxLength(2)
        self.minutes_input.setStyleSheet('font-size: 14px; padding: 5px;')
        input_layout.addWidget(self.minutes_input, 1, 1)
        
        input_layout.addWidget(QLabel('Секунды:'), 2, 0)
        self.seconds_input = QLineEdit('0')
        self.seconds_input.setMaxLength(2)
        self.seconds_input.setStyleSheet('font-size: 14px; padding: 5px;')
        input_layout.addWidget(self.seconds_input, 2, 1)
        
        layout.addLayout(input_layout)
        
        timer_btn_layout = QHBoxLayout()
        
        self.timer_start_btn = QPushButton('Старт')
        self.timer_start_btn.setStyleSheet('''
            QPushButton {
                background-color: #4CAF50;
                color: white;
                font-size: 14px;
                padding: 8px;
                border: none;
                border-radius: 5px;
            }
        ''')
        self.timer_start_btn.clicked.connect(self.start_timer)
        timer_btn_layout.addWidget(self.timer_start_btn)
        
        self.timer_stop_btn = QPushButton('Стоп')
        self.timer_stop_btn.setStyleSheet('''
            QPushButton {
                background-color: #FF9800;
                color: white;
                font-size: 14px;
                padding: 8px;
                border: none;
                border-radius: 5px;
            }
        ''')
        self.timer_stop_btn.clicked.connect(self.stop_timer)
        timer_btn_layout.addWidget(self.timer_stop_btn)
        
        self.timer_reset_btn = QPushButton('Сброс')
        self.timer_reset_btn.setStyleSheet('''
            QPushButton {
                background-color: #F44336;
                color: white;
                font-size: 14px;
                padding: 8px;
                border: none;
                border-radius: 5px;
            }
        ''')
        self.timer_reset_btn.clicked.connect(self.reset_timer)
        timer_btn_layout.addWidget(self.timer_reset_btn)
        
        layout.addLayout(timer_btn_layout)
        widget.setLayout(layout)
        return widget
    
    def toggle_stopwatch(self):
        if not self.stopwatch_running:
            self.stopwatch_running = True
            self.start_stop_btn.setText('Стоп')
            self.start_stop_btn.setStyleSheet('background-color: #FF9800; color: white;')
            self.update_timer.start(100)  
        else:
            self.stopwatch_running = False
            self.start_stop_btn.setText('Старт')
            self.start_stop_btn.setStyleSheet('background-color: #4CAF50; color: white;')
            self.update_timer.stop()
    
    def reset_stopwatch(self):
        self.stopwatch_running = False
        self.stopwatch_elapsed = 0
        self.stopwatch_display.setText('00:00:00')
        self.start_stop_btn.setText('Старт')
        self.start_stop_btn.setStyleSheet('background-color: #4CAF50; color: white;')
        self.update_timer.stop()
    
    def update_stopwatch(self):
        self.stopwatch_elapsed += 100  
        total_seconds = self.stopwatch_elapsed // 1000
        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        seconds = total_seconds % 60
        
        time_str = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
        self.stopwatch_display.setText(time_str)
    
    def start_timer(self):
        if not self.timer_running:
            try:
                hours = int(self.hours_input.text()) if self.hours_input.text() else 0
                minutes = int(self.minutes_input.text()) if self.minutes_input.text() else 0
                seconds = int(self.seconds_input.text()) if self.seconds_input.text() else 0
                
                total_seconds = hours * 3600 + minutes * 60 + seconds
                
                if total_seconds > 0:
                    self.timer_remaining = total_seconds
                    self.timer_running = True
                    self.update_timer_display()
                    self.timer_timer.start(1000)  

                    self.hours_input.setEnabled(False)
                    self.minutes_input.setEnabled(False)
                    self.seconds_input.setEnabled(False)
                    
            except ValueError:
                self.timer_display.setText("Ошибка!")
    
    def stop_timer(self):
        if self.timer_running:
            self.timer_running = False
            self.timer_timer.stop()
            
            
            self.hours_input.setEnabled(True)
            self.minutes_input.setEnabled(True)
            self.seconds_input.setEnabled(True)
    
    def reset_timer(self):
        self.timer_running = False
        self.timer_remaining = 0
        self.timer_display.setText('00:00:00')
        self.timer_display.setStyleSheet('''
            QLabel {
                color: #D32F2F;
                background-color: #FFEBEE;
                border: 2px solid gray;
                border-radius: 10px;
                padding: 15px;
            }
        ''')
        self.timer_timer.stop()
        
        self.hours_input.setEnabled(True)
        self.minutes_input.setEnabled(True)
        self.seconds_input.setEnabled(True)
    
    def update_timer_countdown(self):
        if self.timer_running and self.timer_remaining > 0:
            self.timer_remaining -= 1
            self.update_timer_display()
            
            if self.timer_remaining <= 0:
                self.timer_finished()
    
    def update_timer_display(self):
        hours = self.timer_remaining // 3600
        minutes = (self.timer_remaining % 3600) // 60
        seconds = self.timer_remaining % 60
        
        time_str = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
        self.timer_display.setText(time_str)
        
        
        if self.timer_remaining <= 10:
            self.timer_display.setStyleSheet('''
                QLabel {
                    color: red;
                    background-color: #FFEBEE;
                    border: 2px solid gray;
                    border-radius: 10px;
                    padding: 15px;
                }
            ''')
    
    def timer_finished(self):
        self.timer_running = False
        self.timer_display.setText("00:00:00")
        self.timer_display.setStyleSheet('''
            QLabel {
                color: red;
                background-color: #FFCDD2;
                border: 2px solid red;
                border-radius: 10px;
                padding: 15px;
            }
        ''')
        
        
        self.hours_input.setEnabled(True)
        self.minutes_input.setEnabled(True)
        self.seconds_input.setEnabled(True)
        
        
        QApplication.beep()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = TimerStopwatch()
    window.show()
    sys.exit(app.exec_())