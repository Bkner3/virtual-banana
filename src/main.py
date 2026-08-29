from src.core.cpu import cpu
from src.io.read import read_binary

def main(file):

    cpu(read_binary(file,True))