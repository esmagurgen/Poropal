import sys 
from PySide6.QtWidgets import QApplication,QWidget,QLabel
from PySide6.QtCore import Qt

class PoroWindow(QWidget):
    def _init_(self):
     super()._init_()


     self.setWindowTitle("PoroPal")
     self.resize(400,300)
     self.setWindowFlags(
        Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnBottomHint
    )
     self.setAttribute(
        Qt.WidgetAttribute.WA_TranslucentBackground
    )
    #gecıcı yazı 
     self.label=QLabel("hello,PoroPal!",self)
     self.label.setStyleSheet(
        "color:black;font-size:24px;"
    )
     self.label.adjustSize()
     self.label.move(30,30)

   #fare islemlerını pencerenın algılanmasını saglar
     self.label.setAttribute(
       Qt.WidgetAttribute.WA_TransparentForMouseEvents
   )

  #surukleme konumunu tutar.
     self.drag_position=None

    def mousePressEvent(self,event):
     if event.button()==Qt.MouseButton.LeftButton:
      self.drag_position=(
         event.globalPosition().toPoint() - self.frameGeometry().topLeft()
      )
    def mouseReleaseEvent(self,event):
     if event.button()==Qt.MouseButton.LeftButton:
      self.drag_position=None

app=QApplication(sys.argv)
window=PoroWindow()
window.show()

sys.exit(app.exec())