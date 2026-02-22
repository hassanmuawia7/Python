import sys
import math
import os
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                               QHBoxLayout, QLabel, QPushButton, QFrame,
                               QGraphicsDropShadowEffect, QSystemTrayIcon, QStyle)
from PySide6.QtCore import QTimer, Qt
from PySide6.QtGui import QColor, QFont, QIcon, QPixmap
import winsound

# ---------------------------- CONSTANTS ------------------------------- #
BG_COLOR = "#1a1a2e"
ACCENT_BLUE = "#00d2ff"
WORK_COLOR = "#00d2ff"
BREAK_COLOR = "#e94560"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20


class ModernPomodoro(QMainWindow):
    def __init__(self):
        super().__init__()

        # Timer state
        self.reps = 0
        self.timer_count = 0
        self.is_running = False          # True when a phase is active (counting down)
        self.is_paused = False            # True when the phase is paused
        self.status_label = None
        self.time_display = None
        self.check_marks = None
        self.start_btn = None
        self.reset_btn = None
        self.card = None

        # System Tray
        self.tray = QSystemTrayIcon(self)
        standard_icon = self.style().standardIcon(QStyle.StandardPixmap.SP_ComputerIcon)
        self.tray.setIcon(standard_icon)
        self.tray.show()

        # Main countdown timer
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_countdown)

        # Notification debouncer – only the last notification in a 1‑second burst is shown
        self.notification_timer = QTimer()
        self.notification_timer.setSingleShot(True)
        self.notification_timer.timeout.connect(self._show_pending_notification)
        self.pending_notification = None  # stores (title, message, icon, timeout)

        self.setup_window()
        self.init_ui()

    @staticmethod
    def resource_path(relative_path):
        """Get absolute path to resource, works for dev and for PyInstaller."""
        try:
            base_path = sys._MEIPASS
        except Exception:
            base_path = os.path.abspath(".")
        return os.path.join(base_path, relative_path)

    def setup_window(self):
        self.setWindowTitle("Pomodoro Pro")
        self.setFixedSize(400, 550)

        self.setStyleSheet(f"""
            QMainWindow {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #1a1a2e, stop:1 #16213e);
            }}
            #GlassCard {{
                background-color: rgba(255, 255, 255, 0.05);
                border-radius: 40px;
                border: 1px solid rgba(255, 255, 255, 0.1);
            }}
            #TimerLabel {{
                font-size: 80px;
                font-weight: bold;
                color: {ACCENT_BLUE};
                background: transparent;
            }}
            #StatusLabel {{
                font-size: 14px;
                font-weight: bold;
                letter-spacing: 4px;
                color: #533483;
                text-transform: uppercase;
            }}
            QPushButton {{
                background-color: rgba(255, 255, 255, 0.05);
                border: 1px solid rgba(255, 255, 255, 0.1);
                color: white;
                border-radius: 20px;
                padding: 15px;
                font-size: 13px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: {ACCENT_BLUE};
                color: #1a1a2e;
            }}
            #CheckMarks {{
                color: #00ff88;
                font-size: 20px;
            }}
        """)

    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(30, 50, 30, 50)
        main_layout.setSpacing(20)

        # ----- Tomato Image -----
        tomato_pixmap = QPixmap(self.resource_path("tomato.png"))
        tomato_pixmap = tomato_pixmap.scaled(80, 80,
                                             Qt.AspectRatioMode.KeepAspectRatio,
                                             Qt.TransformationMode.SmoothTransformation)
        tomato_label = QLabel()
        tomato_label.setPixmap(tomato_pixmap)
        tomato_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(tomato_label)

        # Status Label
        self.status_label = QLabel("Ready to Work?")
        self.status_label.setObjectName("StatusLabel")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(self.status_label)

        # The Glass Timer Card
        self.card = QFrame()
        self.card.setObjectName("GlassCard")
        self.card.setFixedSize(300, 250)
        card_layout = QVBoxLayout(self.card)
        card_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.time_display = QLabel("25:00")
        self.time_display.setObjectName("TimerLabel")
        self.time_display.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Neon Glow Effect
        glow = QGraphicsDropShadowEffect()
        glow.setBlurRadius(20)
        glow.setColor(QColor(0, 210, 255, 120))
        glow.setOffset(0, 0)
        self.time_display.setGraphicsEffect(glow)

        card_layout.addWidget(self.time_display)
        main_layout.addWidget(self.card, alignment=Qt.AlignmentFlag.AlignCenter)

        # Checkmarks
        self.check_marks = QLabel("")
        self.check_marks.setObjectName("CheckMarks")
        self.check_marks.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(self.check_marks)

        # Button Layout
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(15)

        self.start_btn = QPushButton("START")
        self.start_btn.clicked.connect(self.toggle_timer)

        self.reset_btn = QPushButton("RESET")
        self.reset_btn.clicked.connect(self.reset_timer_logic)

        btn_layout.addWidget(self.start_btn)
        btn_layout.addWidget(self.reset_btn)
        main_layout.addLayout(btn_layout)

    # ---------------------------- NOTIFICATION DEBOUNCER ------------------------------- #

    def queue_notification(self, title, message, icon, timeout_ms):
        """Stores a notification request and restarts the 1‑second timer."""
        self.notification_timer.stop()
        self.pending_notification = (title, message, icon, timeout_ms)
        self.notification_timer.start(1000)  # 1 second debounce

    def _show_pending_notification(self):
        """Shows the last stored notification."""
        if self.pending_notification:
            title, message, icon, timeout_ms = self.pending_notification
            self.tray.showMessage(title, message, icon, timeout_ms)
            self.pending_notification = None

    # ---------------------------- PAUSE / RESUME LOGIC ------------------------------- #

    def toggle_timer(self):
        """Handles START/PAUSE button clicks."""
        if self.is_running and not self.is_paused:
            # Timer is running → pause it
            self.pause_timer()
        else:
            # Timer is either idle or paused → start/resume
            if self.reps == 0:
                # No session started yet → begin a new work cycle
                self.start_timer_logic()
            else:
                # Session exists but is paused → resume
                self.resume_timer()

    def pause_timer(self):
        """Pauses the countdown."""
        self.timer.stop()
        self.is_running = True    # session still active, but not counting
        self.is_paused = True
        self.start_btn.setText("START")
        self.queue_notification("Pomodoro Paused", "Timer paused. Click START to resume.",
                                QSystemTrayIcon.MessageIcon.Information, 2000)
        winsound.Beep(500, 200)

    def resume_timer(self):
        """Resumes the countdown from where it was paused."""
        self.is_running = True
        self.is_paused = False
        self.start_btn.setText("PAUSE")
        self.timer.start(1000)
        self.queue_notification("Pomodoro Resumed", "Timer resumed. Focus!",
                                QSystemTrayIcon.MessageIcon.Information, 2000)
        winsound.Beep(700, 200)

    # ---------------------------- APP LOGIC ------------------------------- #

    def start_timer_logic(self):
        """Starts a new phase (work/break). Called when beginning a session or after a phase ends."""
        if self.is_running and not self.is_paused:
            return  # already running
        self.is_running = True
        self.is_paused = False
        self.reps += 1

        if self.reps % 8 == 0:
            self.init_phase(LONG_BREAK_MIN * 60, "Long Break", BREAK_COLOR, "Time for a long rest! ☕")
        elif self.reps % 2 == 0:
            self.init_phase(SHORT_BREAK_MIN * 60, "Break", BREAK_COLOR, "Short break time! 🧘")
        else:
            self.init_phase(WORK_MIN * 60, "Work", WORK_COLOR, "Deep work session started! 💻")

    def init_phase(self, seconds, title, color, message):
        self.timer_count = seconds
        self.status_label.setText(title)
        self.status_label.setStyleSheet(f"color: {color}; letter-spacing: 4px;")
        self.time_display.setStyleSheet(f"color: {color}; font-size: 80px;")
        self.start_btn.setText("PAUSE")

        # Queue the notification instead of showing it immediately
        self.queue_notification(title, message, QSystemTrayIcon.MessageIcon.Information, 2000)
        winsound.Beep(700, 400)
        self.timer.start(1000)

    def update_countdown(self):
        if self.timer_count >= 0:
            mins = math.floor(self.timer_count / 60)
            secs = self.timer_count % 60
            self.time_display.setText(f"{mins:02}:{secs:02}")
            self.timer_count -= 1
        else:
            self.timer.stop()
            self.is_running = False
            self.is_paused = False
            self.start_btn.setText("START")
            winsound.Beep(1000, 500)

            # Update checkmarks UI
            marks = "✓" * math.floor(self.reps / 2)
            self.check_marks.setText(marks)

            # Auto-trigger next phase
            self.start_timer_logic()

    def reset_timer_logic(self):
        self.timer.stop()
        self.is_running = False
        self.is_paused = False
        self.reps = 0
        self.timer_count = 0
        self.time_display.setText("25:00")
        self.status_label.setText("Ready to Work?")
        self.status_label.setStyleSheet("color: #533483;")
        self.time_display.setStyleSheet(f"color: {ACCENT_BLUE};")
        self.check_marks.setText("")
        self.start_btn.setText("START")

        # Queue the reset notification
        self.queue_notification("Pomodoro Reset", "Progress cleared.", QSystemTrayIcon.MessageIcon.Warning, 1500)
        winsound.Beep(400, 300)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 10))

    window = ModernPomodoro()
    window.show()
    sys.exit(app.exec())