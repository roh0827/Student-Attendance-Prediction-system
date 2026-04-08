import os
from jinja2 import Environment, FileSystemLoader, TemplateSyntaxError

env = Environment(loader=FileSystemLoader('templates'))
folder = 'templates'
for fname in os.listdir(folder):
    if fname.endswith('.html'):
        try:
            env.get_template(fname)
            print(fname + ' OK')
        except TemplateSyntaxError as e:
            print(fname + ' ERROR ' + str(e))
        except Exception as e:
            print(fname + ' EXCEPTION ' + type(e).__name__ + ': ' + str(e))
