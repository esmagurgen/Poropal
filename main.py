import sys 
from PySide6.QtWidgets import QApplication,QWidget,QLabel
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
class PoroWindow(QWidget):
    def __init__(self):
     super().__init__()


     self.setWindowTitle("PoroPal")
     self.resize(400,300)
     self.setWindowFlags(
        Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnBottomHint
    )
     self.setAttribute(
        Qt.WidgetAttribute.WA_TranslucentBackground
    )
    #Poro gorselını yukleme
     self.label=QLabel(self)
     self.poro_image=QPixmap("assets/poro.png")

     #gorselın boyutunu ayarlama
     self.label.setPixmap(
       self.poro_image.scaled(
         220,
         220,
         Qt.AspectRatioMode.KeepAspectRatio,
         Qt.TransformationMode.SmoothTransformation
       )
     )
     self.label.adjustSize()
     self.label.move(0,0)

   #fare islemlerını pencerenın algılanmasını saglar
     self.label.setAttribute(
       Qt.WidgetAttribute.WA_TransparentForMouseEvents
   )

   #pencere boyutunu ayarlama 
     self.resize(220,220)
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