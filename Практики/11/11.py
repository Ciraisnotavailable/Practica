import sys
import json
import requests

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QTextEdit, QMessageBox
)


class GithubUserViewer(QMainWindow):
    def __init__(self):
        super().__init__()
        self._data = None
        self._build_ui()

    def _build_ui(self):
        self.setWindowTitle("Бойков Кирилл Валерьевич — GitHub User Info")
        self.setGeometry(120, 120, 520, 520)

        root = QWidget()
        self.setCentralWidget(root)

        main = QVBoxLayout()
        root.setLayout(main)

        header = QLabel("Информация о пользователе GitHub")
        header.setAlignment(Qt.AlignCenter)
        header.setStyleSheet("font-size: 16px; font-weight: 600; padding: 8px;")
        main.addWidget(header)

        row = QHBoxLayout()
        row.addWidget(QLabel("Username:"))

        self.input_user = QLineEdit()
        self.input_user.setPlaceholderText("например: torvalds")
        row.addWidget(self.input_user)

        self.btn_load = QPushButton("Получить")
        self.btn_load.clicked.connect(self.fetch_user)
        row.addWidget(self.btn_load)

        main.addLayout(row)

        self.out = QTextEdit()
        self.out.setReadOnly(True)
        self.out.setPlaceholderText("Результат появится здесь...")
        main.addWidget(self.out)

        bottom = QHBoxLayout()

        self.btn_clear = QPushButton("Очистить")
        self.btn_clear.clicked.connect(self.clear_view)
        bottom.addWidget(self.btn_clear)

        self.btn_save = QPushButton("Сохранить JSON")
        self.btn_save.setEnabled(False)
        self.btn_save.clicked.connect(self.save_json)
        bottom.addWidget(self.btn_save)

        main.addLayout(bottom)

    def _set_busy(self, busy: bool):
        self.btn_load.setEnabled(not busy)
        self.btn_load.setText("Загрузка..." if busy else "Получить")

    def clear_view(self):
        self._data = None
        self.out.clear()
        self.btn_save.setEnabled(False)

    def fetch_user(self):
        username = self.input_user.text().strip()
        if not username:
            QMessageBox.warning(self, "Ошибка", "Введите имя пользователя GitHub.")
            return

        self._set_busy(True)
        self.btn_save.setEnabled(False)
        self._data = None

        try:
            url = f"https://api.github.com/users/{username}"
            resp = requests.get(url, timeout=10)

            if resp.status_code != 200:
                QMessageBox.critical(
                    self,
                    "Ошибка",
                    f"Не удалось получить данные.\nКод: {resp.status_code}\nПроверьте username."
                )
                self.out.clear()
                return

            payload = resp.json()

            result = {
                "id": payload.get("id"),
                "name": payload.get("name"),
                "company": payload.get("company"),
                "email": payload.get("email"),
                "created_at": payload.get("created_at"),
                "html_url": payload.get("html_url"),
                "api_url": payload.get("url"),
            }

            self._data = result
            self.out.setText(json.dumps(result, ensure_ascii=False, indent=2))
            self.btn_save.setEnabled(True)
            QMessageBox.information(self, "Готово", "Данные успешно получены.")

        except requests.exceptions.ConnectionError:
            QMessageBox.critical(self, "Ошибка", "Нет подключения к интернету.")
            self.out.clear()
        except requests.exceptions.Timeout:
            QMessageBox.critical(self, "Ошибка", "Сервер не ответил вовремя (timeout).")
            self.out.clear()
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Произошла ошибка: {e}")
            self.out.clear()
        finally:
            self._set_busy(False)

    def save_json(self):
        if not self._data:
            QMessageBox.warning(self, "Ошибка", "Нет данных для сохранения.")
            return

        username = self.input_user.text().strip() or "github_user"
        filename = f"{username}_info.json"

        try:
            with open(filename, "w", encoding="utf-8") as f:
                json.dump(self._data, f, ensure_ascii=False, indent=2)
            QMessageBox.information(self, "Сохранено", f"Файл создан:\n{filename}")
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось записать файл:\n{e}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = GithubUserViewer()
    w.show()
    sys.exit(app.exec_())
