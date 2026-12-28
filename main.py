import sys 
from PySide6.QtWidgets import QApplication,QWidget,QLabel
from PySide6.QtCore import Qt

app=QApplication(sys.argv)
window=QWidget()
window.setWindowTitle("PoroPal")
window.resize(400,300)

#Pencereceyi cercevesiz yapar 
window.setWindowFlags(
    Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint)

#pencereyı arka planını seffaf yapar
window.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

label = QLabel("Hello, PoroPal!")
label.setStyleSheet("color: black; font-size: 24px;")
label.adjustSize()
label.move(30, 30)
label.setParent(window)
label.show()
window.show()
sys.exit(app.exec())