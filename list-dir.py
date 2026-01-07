import click
import pathlib

VERSION = "0.1.0"

@click.command()
@click.version_option(VERSION, message="%(version)s")
@click.argument("path", type=click.Path(exists=True))


def list(path):

    dir = pathlib.Path(path)

    print(f"{path}:")
    for i in range(len(path) + 1):
        print("-", end="")
    print("")
    for filepath in dir.iterdir():
        print(filepath)

if __name__== "__main__":
    list()
