from PyQt6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Менеджер задач (0)")
        self.resize(500, 400)
        self.init_ui()
        self.connect_signals()

    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        self.input_label = QLabel("Новая задача")

        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText("Название задачи")

        self.add_button = QPushButton("Добавить")
        self.task_list = QListWidget()
        self.done_button = QPushButton("Выполнено")
        self.delete_button = QPushButton("Удалить")
        self.clear_button = QPushButton("Очистить всё")
        self.counter_label = QLabel("Количество задач: 0")

        input_layout = QHBoxLayout()
        input_layout.addWidget(self.task_input)
        input_layout.addWidget(self.add_button)

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(self.done_button)
        buttons_layout.addWidget(self.delete_button)
        buttons_layout.addWidget(self.clear_button)

        main_layout = QVBoxLayout()
        main_layout.addWidget(self.input_label)
        main_layout.addLayout(input_layout)
        main_layout.addWidget(self.task_list)
        main_layout.addLayout(buttons_layout)
        main_layout.addWidget(self.counter_label)

        central_widget.setLayout(main_layout)
        self.statusBar().showMessage("Готово к работе")

    def connect_signals(self):
        self.add_button.clicked.connect(self.add_task)
        self.task_input.returnPressed.connect(self.add_task)
        self.done_button.clicked.connect(self.toggle_done)
        self.delete_button.clicked.connect(self.delete_task)
        self.clear_button.clicked.connect(self.clear_tasks)

    def add_task(self):
        text = self.task_input.text().strip()
        if not text:
            QMessageBox.warning(self, "Ошибка", "Введите название задачи")
            self.statusBar().showMessage("Ошибка: пустая задача")
            return
        self.task_list.addItem(text)
        self.task_input.clear()
        self.update_counter()
        self.statusBar().showMessage(f"Добавлена задача: {text}")

    def toggle_done(self):
        item = self.task_list.currentItem()
        if item is None:
            QMessageBox.warning(self, "Ошибка", "Выберите задачу")
            return

        text = item.text()
        font = item.font()
        if text.startswith("[✓] "):
            item.setText(text[4:])
            font.setStrikeOut(False)
            self.statusBar().showMessage("Отметка выполнения снята")
        else:
            item.setText(f"[✓] {text}")
            font.setStrikeOut(True)
            self.statusBar().showMessage("Задача отмечена как выполненная")
        item.setFont(font)

    def delete_task(self):
        row = self.task_list.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Ошибка", "Выберите задачу для удаления")
            return

        answer = QMessageBox.question(
            self,
            "Удаление",
            "Удалить выбранную задачу?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if answer == QMessageBox.StandardButton.Yes:
            self.task_list.takeItem(row)
            self.update_counter()
            self.statusBar().showMessage("Задача удалена")

    def clear_tasks(self):
        if self.task_list.count() == 0:
            QMessageBox.information(self, "Информация", "Список задач уже пуст")
            self.statusBar().showMessage("Список задач уже пуст")
            return

        answer = QMessageBox.question(
            self,
            "Очистка",
            "Очистить весь список задач?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if answer == QMessageBox.StandardButton.Yes:
            self.task_list.clear()
            self.update_counter()
            self.statusBar().showMessage("Список задач очищен")

    def update_counter(self):
        count = self.task_list.count()
        self.counter_label.setText(f"Количество задач: {count}")
        self.setWindowTitle(f"Менеджер задач ({count})")