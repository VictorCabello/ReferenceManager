from .main import extract_metadata, to_obsidian_markdown
import sys

def main():
    url = sys.argv[1]
    meta = extract_metadata(url)
    print(meta)
