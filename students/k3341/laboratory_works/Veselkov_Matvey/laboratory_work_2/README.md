# К3341 · Веселков Матвей · ЛР2

Локальный учебный проект. Нужны Python 3.9–3.10, запущенный PostgreSQL и права на создание базы. Для подключения используются PGUSER, PGHOST, PGPASSWORD при необходимости.

~~~sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
createdb flights
python manage.py makemigrations project_first_app
python manage.py migrate
python manage.py createsuperuser
python manage.py shell < demo.py
python manage.py test
python manage.py runserver
~~~

Табло http://127.0.0.1:8000/ — восемь учебных рейсов. Админка /admin/. Для проверки ролей войдите под суперпользователем и зарегистрируйте пассажира в другом браузере. В тестах нужна возможность создавать временную базу.

Практики доступны под суперпользователем по /owner/ и /car/. Скрипт создаёт демонстрационные записи напрямую. Для ручной части практики добавьте трёх владельцев и три машины через формы, проверьте периоды владения в админке.

Отчёт запускается отдельно командой mkdocs serve -a 127.0.0.1:8001.
