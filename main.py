# mvc_app/main.py

from controller import TodoController

if __name__ == "__main__":
    app = TodoController()
    app.run()