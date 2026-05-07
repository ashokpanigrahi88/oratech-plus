setenv.bat
python manage.py shell
python manage.py check --verbosity 3
python -X importtime manage.py check
from django.conf import settings
from django.db import connection
import .oratech.settings import base
connection.ensure_connection()
import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'oratech.settings.base')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'oratech.settings.local')
import django
django.setup()
from django.conf import settings
print(settings.DATABASES)

from django.db import connection
connection.ensure_connection()

python manage.py runserver 8080
python -W error::RuntimeWarning manage.py shell

python -W error::RuntimeWarning manage.py runserver 8080

from django.contrib.auth.models import User

user = User.objects.get(username='admin')
user.set_password('new_password')
user.save()