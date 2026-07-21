import sys
from datetime import datetime, date
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                               QHBoxLayout, QLabel, QPushButton, QDateEdit, 
                               QGroupBox, QGridLayout, QMessageBox)
from PySide6.QtCore import Qt, QDate, Signal
from PySide6.QtGui import QFont, QPixmap, QPalette, QColor, QBrush
from PIL import Image
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import io
from moon_phase_calculator import MoonPhaseCalculator  # Import your existing class


class MoonPhaseWidget(QWidget):
    """Custom widget to display moon phase visualization"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.figure = Figure(figsize=(4, 4), dpi=100)
        self.canvas = FigureCanvas(self.figure)
        self.ax = self.figure.add_subplot(111)
        self.ax.axis('off')
        
        layout = QVBoxLayout()
        layout.addWidget(self.canvas)
        self.setLayout(layout)
        
    def update_phase_image(self, phase_name):
        """Update the moon phase visualization"""
        img_phase = {
            "New Moon": "new_moon.png",
            "Waxing Crescent": "waxing_crescent.png",
            "First Quarter": "first_quarter.png",
            "Waxing Gibbous": "waxing_gibbous.png",
            "Full Moon": "full_moon.png",
            "Waning Gibbous": "waning_gibbous.png",
            "Last Quarter": "last_quarter.png",  # CORRECTION: was "third_quarter.png"
            "Waning Crescent": "waning_crescent.png"
        }
        
        url_image = "img_moon/" + img_phase.get(phase_name, "new_moon.png")
        
        try:
            # Clear previous plot
            self.ax.clear()
            self.ax.axis('off')
            
            # Load and display image
            img = Image.open(url_image)
            self.ax.imshow(img)
            self.ax.set_title(phase_name, fontsize=12, fontweight='bold')
            self.canvas.draw()
        except FileNotFoundError:
            # Display text if image not found
            self.ax.clear()
            self.ax.text(0.5, 0.5, f"{phase_name}\n(Image not found)", 
                        ha='center', va='center', fontsize=14)
            self.ax.axis('off')
            self.canvas.draw()
            print(f"Image not found: {url_image}")


class MoonPhaseGUI(QMainWindow):
    """Main GUI window for Moon Phase Calculator"""
    
    def __init__(self):
        super().__init__()
        self.calculator = MoonPhaseCalculator()
        self.init_ui()
        
    def init_ui(self):
        """Initialize the user interface"""
        self.setWindowTitle("Moon Phase Calculator")
        self.setMinimumSize(800, 600)
        
        # Set background color (unchanged)
        self.setStyleSheet("""
            QMainWindow {
                background-color: #FFD1DC;
            }
            QLabel {
                color: #800080;
                font-size: 14px;
            }
            QGroupBox {
                color: #ecf0f1;
                font-size: 16px;
                font-weight: bold;
                border: 2px solid #34495e;
                border-radius: 8px;
                margin-top: 10px;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
                color: #000;
            }
            QPushButton {
                background-color: #f00198;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 5px;
                font-size: 14px;
                font-weight: bold; 
            }
            QPushButton:hover {
                background-color: #8B0000;
            }
            QPushButton:pressed {
                background-color: #301934;
            }
            QDateEdit {
                background-color: white;
                padding: 5px;
                border-radius: 3px;
                font-size: 14px;
            }
            QLabel#info_label {
                font-size: 18px;
                font-weight: bold;
                color: #f1c40f;
            }
        """)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)
        
        # Title
        title_label = QLabel(" MOON PHASE CALCULATOR ")
        title_label.setAlignment(Qt.AlignCenter)
        title_font = QFont("Arial", 20, QFont.Bold)
        title_label.setFont(title_font)
        title_label.setStyleSheet("color: #f00198; margin: 20px; font-size: 30px;")
        main_layout.addWidget(title_label)
        
        # Content layout (horizontal)
        content_layout = QHBoxLayout()
        main_layout.addLayout(content_layout)
        
        # Left panel - Controls and info
        left_panel = QWidget()
        left_layout = QVBoxLayout()
        left_panel.setLayout(left_layout)
        
        # Date selection group
        date_group = QGroupBox("Date Selection")
        date_layout = QGridLayout()
        
        date_layout.addWidget(QLabel("Select Date:"), 0, 0)
        self.date_edit = QDateEdit()
        self.date_edit.setDate(QDate.currentDate())
        self.date_edit.setCalendarPopup(True)
        self.date_edit.setDisplayFormat("yyyy-MM-dd")
        date_layout.addWidget(self.date_edit, 0, 1)
        
        # Buttons
        self.today_button = QPushButton("Today")
        self.today_button.clicked.connect(self.show_today_phase)
        date_layout.addWidget(self.today_button, 1, 0)
        
        self.calculate_button = QPushButton("Calculate Phase")
        self.calculate_button.clicked.connect(self.calculate_phase)
        date_layout.addWidget(self.calculate_button, 1, 1)
        
        date_group.setLayout(date_layout)
        left_layout.addWidget(date_group)
        
        # Moon information group
        info_group = QGroupBox("Moon Information")
        info_layout = QGridLayout()
        
        # Create labels for moon information
        info_layout.addWidget(QLabel("Phase:"), 0, 0)
        self.phase_label = QLabel("-")
        self.phase_label.setStyleSheet("color: #f00198; font-size: 20px;")
        self.phase_label.setObjectName("info_label")
        info_layout.addWidget(self.phase_label, 0, 1)
        
        info_layout.addWidget(QLabel("Illumination:"), 1, 0)
        self.illumination_label = QLabel("-")
        info_layout.addWidget(self.illumination_label, 1, 1)
        
        info_layout.addWidget(QLabel("Phase Angle:"), 2, 0)
        self.angle_label = QLabel("-")
        info_layout.addWidget(self.angle_label, 2, 1)
        
        info_layout.addWidget(QLabel("Moon Age:"), 3, 0)
        self.age_label = QLabel("-")
        info_layout.addWidget(self.age_label, 3, 1)
        
        info_group.setLayout(info_layout)
        left_layout.addWidget(info_group)
        
        # Add stretch to push content up
        left_layout.addStretch()
        
        # Right panel - Moon visualization
        right_panel = QGroupBox("Moon Visualization")
        right_layout = QVBoxLayout()
        
        self.moon_widget = MoonPhaseWidget()
        right_layout.addWidget(self.moon_widget)
        
        right_panel.setLayout(right_layout)
        
        # Add panels to content layout
        content_layout.addWidget(left_panel, 1)
        content_layout.addWidget(right_panel, 1)
        
        # Status bar
        self.statusBar().showMessage("Ready")
        self.statusBar().setStyleSheet("color: #000000; background-color: #f00198;")
        
        # Calculate initial phase
        self.show_today_phase()
        
    def show_today_phase(self):
        """Show today's moon phase"""
        self.date_edit.setDate(QDate.currentDate())
        self.calculate_phase()
        
    def calculate_phase(self):
        """Calculate and display moon phase for selected date"""
        try:
            # Get date from date picker
            qdate = self.date_edit.date()
            target_date = date(qdate.year(), qdate.month(), qdate.day())
            
            # CORRECTION: Changed method name to match moon_phase_calculator.py
            phase_info = self.calculator.get_moon_phase_data(target_date)
            
            # Update labels
            self.phase_label.setText(phase_info['phase_name'])
            self.illumination_label.setText(f"{phase_info['illumination_percent']:.1f}%")
            self.angle_label.setText(f"{phase_info['phase_angle_degrees']:.1f}°")
            self.age_label.setText(f"{phase_info['moon_age_days']:.1f} days")
            
            # Update visualization
            self.moon_widget.update_phase_image(phase_info['phase_name'])
            
            # Update status bar
            self.statusBar().showMessage(f"Calculated phase for {target_date}", 0)
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to calculate moon phase:\n{str(e)}")
            self.statusBar().showMessage("Error calculating phase")
            
    def keyPressEvent(self, event):
        """Handle keyboard shortcuts"""
        if event.key() == Qt.Key_Escape:
            self.close()
        elif event.key() == Qt.Key_T:
            self.show_today_phase()
        elif event.key() == Qt.Key_Return or event.key() == Qt.Key_Enter:
            self.calculate_phase()


def main():
    """Main function to run the GUI application"""
    app = QApplication(sys.argv)
    
    # Set application icon (optional)
    app.setApplicationName("Moon Phase Calculator")
    
    # Create and show main window
    window = MoonPhaseGUI()
    window.show()
    
    # Run the application
    sys.exit(app.exec())


if __name__ == "__main__":
    main()