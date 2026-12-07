from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QLabel, QLineEdit,
    QPushButton, QListWidget, QVBoxLayout, QHBoxLayout,
    QMessageBox
)
from PyQt6.QtGui import QColor

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Менеджер задач")
        self.resize(500, 400)
 
        self.init_ui()
        self.connect_signals()
        self.update_counter()

    def init_ui(self):
        self.setWindowTitle("Менеджер задач")
        self.resize(500, 400)

        self.title_label = QLabel("Новая задача")
        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText("Название задачи")
        self.add_button = QPushButton("Добавить")
        self.task_list = QListWidget()
        self.done_list = QListWidget()
        self.delete_button = QPushButton("Удалить")
        self.clear_button = QPushButton("Очистить всё")
        self.done_button = QPushButton("Задача выполнена")
        self.clear_done_button = QPushButton("Очистить выполненные задачи")
        self.counter_label = QLabel("Количество задач: 0")
        self.done_counter_label = QLabel("Количество выполненных задач: 0")

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        input_layout = QHBoxLayout()
        input_layout.addWidget(self.task_input)
        input_layout.addWidget(self.add_button)

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(self.delete_button)
        buttons_layout.addWidget(self.clear_button)
        buttons_layout.addWidget(self.done_button)
        buttons_layout.addWidget(self.clear_done_button)

        count_layout = QHBoxLayout()
        count_layout.addWidget(self.counter_label)
        count_layout.addWidget(self.done_counter_label)

        main_layout = QVBoxLayout()
        main_layout.addWidget(self.title_label)
        main_layout.addLayout(input_layout)
        main_layout.addWidget(self.task_list)
        main_layout.addWidget(self.done_list)
        main_layout.addLayout(buttons_layout)
        main_layout.addLayout(count_layout)

        central_widget.setLayout(main_layout)

    def connect_signals(self):
        self.add_button.clicked.connect(self.add_task)
        self.task_input.returnPressed.connect(self.add_task)
        self.delete_button.clicked.connect(self.delete_task)
        self.clear_button.clicked.connect(self.clear_tasks)
        self.done_button.clicked.connect(self.done_task)
        self.clear_done_button.clicked.connect(self.clear_done_tasks)


    def add_task(self):
        text = self.task_input.text().strip()

        if text:
            self.task_list.addItem(text)
            self.task_input.clear()
        else:
            QMessageBox.warning(
                self,
                "Ошибка",
                "Введите название задачи"
            )

        self.update_counter()
        self.statusBar().showMessage(f"Добавлена задача: {text}", 3000)


    def delete_task(self):
        row = self.task_list.currentRow()

        if row >= 0:
            answer = QMessageBox.question(
                self,
                "Удаление",
                "Удалить выбранную задачу?"
            )
            if answer == QMessageBox.StandardButton.Yes:
                self.task_list.takeItem(row)
                self.statusBar().showMessage("Задача удалена", 3000)


        else:
            QMessageBox.warning(
                self,
                "Ошибка",
                "Строка не выбрана"
            )

        self.update_counter()

    def clear_tasks(self):
        answer = QMessageBox.question(
                self,
                "Очистка",
                "Очистить всё"
            )
        if answer == QMessageBox.StandardButton.Yes:
            self.task_list.clear()
            self.done_list.clear()
            self.statusBar().showMessage("Списки очищены", 3000)

        self.update_counter()
        self.update_done_counter()

    def update_counter(self):
        count = self.task_list.count()
        self.counter_label.setText(
            f"Количество задач: {count}"
        )

    def done_task(self):
        row = self.task_list.currentRow()        

        if row >= 0:
            item = self.task_list.takeItem(row)
            self.done_list.addItem(item)

        self.update_done_counter()
        self.update_counter()
        self.statusBar().showMessage("Задача выполнена", 3000)

    def update_done_counter(self):
        count = self.done_list.count()
        self.done_counter_label.setText(
            f"Количество выполненных задач: {count}"
        )

    def clear_done_tasks(self):
        self.done_list.clear()
        self.update_done_counter()
        self.statusBar().showMessage("Список очищен", 3000)

    