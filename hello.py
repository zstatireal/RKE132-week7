from greeting import get_greeting

def say_hello(daytime, first_name):
    #kõik on ainult siin sees
    #sulu sees muutujad, mida siin isoleeritud kohas kasutada

    greeting = get_greeting(daytime)
    print(f"{greeting}, {first_name}!")