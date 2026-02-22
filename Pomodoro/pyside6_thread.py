import sys
import math
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                               QHBoxLayout, QLabel, QPushButton, QFrame,
                               QGraphicsDropShadowEffect)
from PySide6.QtCore import QTimer, Qt
from PySide6.QtGui import QColor, QFont
from winotify import Notification  # Modern Windows notifications
import winsound

# ---------------------------- CONSTANTS ------------------------------- #
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
ACCENT_BLUE = "#00d2ff"
BREAK_COLOR = "#e94560"


class ModernPomodoro(QMainWindow):
    def __init__(self):
        super().__init__()

        # Initialize attributes for PyCharm logic checks
        self.reps = 0
        self.timer_count = 0
        self.is_running = False
        self.status_label = None
        self.time_display = None
        self.check_marks = None

        # Logic Engine
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_countdown)

        self.setup_window()
        self.init_ui()

    def setup_window(self):
        self.setWindowTitle("Pomodoro Pro")
        self.setFixedSize(400, 550)
        self.setStyleSheet("""
            QMainWindow { 
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #1a1a2e, stop:1 #16213e); 
            }
            #GlassCard {
                background-color: rgba(255, 255, 255, 0.05);
                border-radius: 40px;
                border: 1px solid rgba(255, 255, 255, 0.1);
            }
            #TimerLabel { 
                font-size: 80px; 
                font-weight: bold; 
                color: #00d2ff; 
                background: transparent;
            }
            #StatusLabel { 
                font-size: 14px; 
                font-weight: bold; 
                letter-spacing: 4px; 
                color: #533483; 
                text-transform: uppercase;
            }
            QPushButton {
                background-color: rgba(255, 255, 255, 0.05);
                border: 1px solid rgba(255, 255, 255, 0.1);
                color: white;
                border-radius: 20px;
                padding: 15px;
                font-weight: bold;
            }
            QPushButton:hover { 
                background-color: #00d2ff; 
                color: #1a1a2e; 
            }
        """)

    def init_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(30, 50, 30, 50)

        self.status_label = QLabel("Focus Mode")
        self.status_label.setObjectName("StatusLabel")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(self.status_label)

        self.card = QFrame()
        self.card.setObjectName("GlassCard")
        self.card.setFixedSize(300, 250)
        card_lay = QVBoxLayout(self.card)

        self.time_display = QLabel("25:00")
        self.time_display.setObjectName("TimerLabel")
        self.time_display.setAlignment(Qt.AlignmentFlag.AlignCenter)

        glow = QGraphicsDropShadowEffect()
        glow.setBlurRadius(20)
        glow.setColor(QColor(0, 210, 255, 130))
        glow.setOffset(0, 0)
        self.time_display.setGraphicsEffect(glow)

        card_lay.addWidget(self.time_display)
        main_layout.addWidget(self.card, alignment=Qt.AlignmentFlag.AlignCenter)

        self.check_marks = QLabel("")
        self.check_marks.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.check_marks.setStyleSheet("color: #00ff88; font-size: 20px;")
        main_layout.addWidget(self.check_marks)

        btns = QHBoxLayout()
        btns.setSpacing(15)
        start_btn = QPushButton("START")
        start_btn.clicked.connect(self.start_timer_logic)
        reset_btn = QPushButton("RESET")
        reset_btn.clicked.connect(self.reset_timer_logic)

        btns.addWidget(start_btn)
        btns.addWidget(reset_btn)
        main_layout.addLayout(btns)

    def send_system_notification(self, title, message):
        """Sends a high-priority native Windows notification."""
        toast = Notification(
            app_id="Pomodoro Pro",
            title=title,
            msg=message,
            duration="short"  # Key fix: Tells Windows to clear it faster
        )
        toast.show()
        winsound.Beep(800, 100)

    def start_timer_logic(self):
        if self.is_running:
            return
        self.is_running = True
        self.reps += 1

        if self.reps % 8 == 0:
            self.init_phase(LONG_BREAK_MIN * 60, "Long Break", BREAK_COLOR)
        elif self.reps % 2 == 0:
            self.init_phase(SHORT_BREAK_MIN * 60, "Short Break", BREAK_COLOR)
        else:
            self.init_phase(WORK_MIN * 60, "Work Session", ACCENT_BLUE)

    def init_phase(self, seconds, title, color):
        self.timer_count = seconds
        self.status_label.setText(title)
        self.status_label.setStyleSheet(f"color: {color}; letter-spacing: 4px;")
        self.time_display.setStyleSheet(f"color: {color}; font-size: 80px;")

        self.send_system_notification(title, f"{title} has started!")
        self.timer.start(1000)

    def update_countdown(self):
        if self.timer_count >= 0:
            self.time_display.setText(f"{self.timer_count // 60:02}:{self.timer_count % 60:02}")
            self.timer_count -= 1
        else:
            self.timer.stop()
            self.is_running = False
            self.check_marks.setText("✓" * (self.reps // 2))
            self.start_timer_logic()

    def reset_timer_logic(self):
        self.timer.stop()
        self.is_running = False
        self.reps = 0
        self.time_display.setText("25:00")
        self.time_display.setStyleSheet(f"color: {ACCENT_BLUE}; font-size: 80px;")
        self.status_label.setText("Focus Mode")
        self.check_marks.setText("")
        self.send_system_notification("Timer Reset", "All progress has been cleared.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 10))
    window = ModernPomodoro()
    window.show()
    sys.exit(app.exec())