# ! radio button kulllanımı =genellikle birden fazla seçenek arasından yalnızca birinin seçilmesine izin vermek için kullanılır.

import sys
from PyQt5.QtWidgets import QWidget,QApplication,QCheckBox,QLabel,QPushButton,QVBoxLayout

class Pencere(QWidget):
    
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        pass