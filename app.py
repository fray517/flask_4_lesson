"""
Flask приложение для отображения текущей даты и времени.
"""
from datetime import datetime

from flask import Flask, render_template_string

app = Flask(__name__)


@app.route('/')
def index():
    """
    Главная страница, отображающая текущие дату и время.
    
    Returns:
        str: HTML страница с текущей датой и временем.
    """
    current_datetime = datetime.now()
    formatted_date = current_datetime.strftime('%d.%m.%Y')
    formatted_time = current_datetime.strftime('%H:%M:%S')
    
    html_template = """
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Текущая дата и время</title>
        <style>
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
                margin: 0;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            }
            .container {
                background: white;
                padding: 40px;
                border-radius: 20px;
                box-shadow: 0 10px 40px rgba(0, 0, 0, 0.2);
                text-align: center;
            }
            h1 {
                color: #333;
                margin-bottom: 30px;
                font-size: 2.5em;
            }
            .datetime {
                font-size: 3em;
                color: #667eea;
                font-weight: bold;
                margin: 20px 0;
            }
            .date {
                color: #764ba2;
            }
            .time {
                color: #667eea;
                margin-top: 10px;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Текущая дата и время</h1>
            <div class="datetime">
                <div class="date">{{ date }}</div>
                <div class="time">{{ time }}</div>
            </div>
        </div>
    </body>
    </html>
    """
    
    return render_template_string(
        html_template,
        date=formatted_date,
        time=formatted_time
    )


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

