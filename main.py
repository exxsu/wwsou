from flask import Flask, render_template_string
import os

app = Flask(__name__)

# Данные профиля (меняй под себя)
profile = {
    "name": "wwsou",
    "bio": "//////////////////////",
    "status": "she/her • 21 • artist",
    "links": [
        {"name": "Discord", "url": "#", "icon": "fab fa-discord"},
        # 👇 Ссылка исправлена здесь
        {"name": "Telegram", "url": "https://t.me/coldveines", "icon": "fab fa-telegram"},
        {"name": "SoundCloud", "url": "https://soundcloud.com/wwsoulikedme/tracks", "icon": "fab fa-instagram"},
        {"name": "Yandex Music", "url": "https://music.yandex.ru/playlists/da65f476-5ca9-657b-9de7-eefec3452648?utm_source=desktop&utm_medium=copy_link", "icon": "fab fa-tiktok"},
        {"name": "Pinterest", "url": "https://ru.pinterest.com/yokiora/", "icon": "fab fa-pinterest"},
    ]
}

@app.route('/')
def index():
    # Убедитесь, что файл index.html находится в той же папке
    if os.path.exists('index.html'):
        with open('index.html', 'r', encoding='utf-8') as f:
            html = f.read()
        return render_template_string(html, profile=profile)
    else:
        return "Ошибка: Файл index.html не найден!"

if __name__ == '__main__':
    print("\n🚀 Сайт запущен: http://localhost:5000\n")
    app.run(debug=True, port=5000)