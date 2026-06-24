from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QLineEdit, QComboBox, QDoubleSpinBox, QPushButton
)
from PyQt6.QtCore import Qt

class Ui_GameVaultMainWindow:
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("GameVaultMainWindow")
        MainWindow.resize(400, 300)
        MainWindow.setWindowTitle("GameVault - Менеджер Игр")

        # Центральный виджет и основной вертикальный лейаут
        self.central_widget = QWidget(MainWindow)
        self.main_layout = QVBoxLayout(self.central_widget)

        # Поле ввода названия игры
        self.title_layout = QHBoxLayout()
        self.lbl_title = QLabel("Название игры:", self.central_widget)
        self.txt_title = QLineEdit(self.central_widget)
        self.title_layout.addWidget(self.lbl_title)
        self.title_layout.addWidget(self.txt_title)
        self.main_layout.addLayout(self.title_layout)

        # Выбор платформы (QComboBox)
        self.platform_layout = QHBoxLayout()
        self.lbl_platform = QLabel("Платформа:", self.central_widget)
        self.cmb_platform = QComboBox(self.central_widget)
        self.cmb_platform.addItems(["PC", "PS5", "Xbox", "Nintendo Switch"])
        self.platform_layout.addWidget(self.lbl_platform)
        self.platform_layout.addWidget(self.cmb_platform)
        self.main_layout.addLayout(self.platform_layout)

        # Ввод цены (QDoubleSpinBox)
        self.price_layout = QHBoxLayout()
        self.lbl_price = QLabel("Цена ($):", self.central_widget)
        self.sb_price = QDoubleSpinBox(self.central_widget)
        self.sb_price.setRange(0.00, 9999.99)
        self.sb_price.setSingleStep(0.50)
        self.price_layout.addWidget(self.lbl_price)
        self.price_layout.addWidget(self.sb_price)
        self.main_layout.addLayout(self.price_layout)

        # Кнопки управления
        self.button_layout = QHBoxLayout()
        self.btn_add = QPushButton("Добавить", self.central_widget)
        self.btn_clear = QPushButton("Очистить", self.central_widget)
        self.button_layout.addWidget(self.btn_add)
        self.button_layout.addWidget(self.btn_clear)
        self.main_layout.addLayout(self.button_layout)

        # Установка центрального виджета
        MainWindow.setCentralWidget(self.central_widget)
