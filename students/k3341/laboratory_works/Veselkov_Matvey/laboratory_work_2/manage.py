import os, sys
from django.core.management import execute_from_command_line
os.environ.setdefault('DJANGO_SETTINGS_MODULE','django_project_veselkov.settings')
execute_from_command_line(sys.argv)
