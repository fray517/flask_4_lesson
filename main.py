"""
Flask приложение с тремя страницами: главная, блог и контакты.
"""
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def index():
    """
    Главная страница сайта.
    
    Returns:
        str: HTML страница главной страницы.
    """
    return render_template('index.html')


@app.route('/blog')
def blog():
    """
    Страница блога с статьями.
    
    Returns:
        str: HTML страница блога.
    """
    return render_template('blog.html')


@app.route('/contacts')
def contacts():
    """
    Страница с контактной информацией.
    
    Returns:
        str: HTML страница контактов.
    """
    return render_template('contacts.html')


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

