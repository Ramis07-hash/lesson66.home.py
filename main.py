import sys
from PyQt6.QtWidgets import QMainWindow, QApplication, QMessageBox
from ui import Ui_GameVaultMainWindow

class GameVaultWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        # Инициализация интерфейса
        self.ui = Ui_GameVaultMainWindow()
        self.ui.setupUi(self)

        # Подключение сигналов к слотам (методам класса с префиксом _on_)
        self.ui.btn_add.clicked.connect(self._on_add_clicked)
        self.ui.btn_clear.clicked.connect(self._on_clear_clicked)

    def _on_add_clicked(self):
        """Слот для обработки нажатия кнопки 'Добавить'"""
        title = self.ui.txt_title.text().strip()
        platform = self.ui.cmb_platform.currentText()
        price = self.ui.sb_price.value()

        # Валидация заполнения названия
        if not title:
            QMessageBox.warning(self, "Ошибка ввода", "Введите название игры!")
            return

        # Валидация цены (согласно требованию: цена должна быть > 0)
        if price <= 0:
            QMessageBox.warning(
                self, 
                "Некорректная цена", 
                "Цена должна быть строго больше 0.00!"
            )
            return

        # Логика успешного добавления (например, вывод в консоль)
        print(f"Добавлено: {title} | Платформа: {platform} | Цена: {price:.2f}")
        
        # Опционально: очищаем поля после успешного добавления
        self._on_clear_clicked()

    def _on_clear_clicked(self):
        """Слот для сброса всех полей формы"""
        self.ui.txt_title.clear()
        self.ui.cmb_platform.setCurrentIndex(0) # Сброс на первый элемент (PC)
        self.ui.sb_price.setValue(0.00)         # Сброс цены до нуля


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = GameVaultWindow()
    window.show()
    sys.argv = [""] # Инструкция для избежания конфликтов в некоторых IDE
    sys.exit(app.exec())
