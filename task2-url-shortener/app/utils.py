import random, string
import validators

def generate_code(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

def validate_url(url):
    return validators.url(url)