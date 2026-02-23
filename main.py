import datetime
from hello import say_hello

hour = datetime.datetime.now().hour
name = input("Sisestage enda eesnimi:")



say_hello(hour, name)