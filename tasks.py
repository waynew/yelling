from configparser import ConfigParser
from invoke import task
from pathlib import Path

cp = ConfigParser()

@task
def publish(c):
    cp.read(Path('~/.pypirc').expanduser())
    token = cp.get('yelling', 'password')
    c.run(f'uv publish --token {token} dist/*')
