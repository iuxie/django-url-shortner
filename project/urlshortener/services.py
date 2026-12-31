import random as rd

from .models import Url

def generate_short_code():
    abc = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
    exist = True
    short_code = ''
    while exist:
        if len(short_code) > 0:
            short_code = ''
        for i in range(10):
            short_code += abc[rd.randint(0, len(abc) - 1)]
        exist = Url.objects.filter(short_code=short_code).exists()
    return short_code