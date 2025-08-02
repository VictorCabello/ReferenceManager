import requests
from requests import Response
from bs4 import BeautifulSoup
from collections import namedtuple
import sys
import json

MetaData = namedtuple('Meta', ['name', 'content', 'property'])

def extract_metadata(url: str):
    resp: Response = requests.get(url)
    soup: BeautifulSoup = BeautifulSoup(resp.text, 'html.parser')
    meta_tags: list  = soup.find_all('meta')
    metadata : list = [ m.attrs for m in meta_tags]
    return metadata

    

    # if 'youtube.com' in url or 'youtu.be' in url:
    #     meta = extract_youtube_metadata(url)
    # else:
    #     meta = extract_general_metadata(url)
    # return meta


def extract_general_metadata(url):
    resp = requests.get(url)
    soup = BeautifulSoup(resp.text, 'html.parser')
    title = soup.title.string.strip() if soup.title else ''
    description = ''
    desc_tag = soup.find('meta', attrs={'name': 'description'})
    if desc_tag and desc_tag.get('content'):
        description = desc_tag['content'].strip()
    return {
        'title': title,
        'description': description,
        'url': url
    }

def extract_youtube_metadata(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')

        title = soup.title.string.strip() if soup.title and soup.title.string else ''
        desc_tag = soup.find('meta', attrs={'name': 'description'})
        description = desc_tag['content'].strip() if desc_tag and desc_tag.get('content') else ''
        uploader = ''
        upload_date = ''
        duration = ''
        tags = []

        return {
            'title': title,
            'description': description,
            'url': url,
            'uploader': uploader,
            'upload_date': upload_date,
            'duration': duration,
            'tags': tags
        }
    except Exception as e:
        print(f"Metadata extraction error: {e}")
        return extract_general_metadata(url)

def to_obsidian_markdown(meta):
    frontmatter = {
        'title': meta.get('title', ''),
        'url': meta.get('url', ''),
        'uploader': meta.get('uploader', ''),
        'upload_date': meta.get('upload_date', ''),
        'duration': meta.get('duration', ''),
        'tags': meta.get('tags', [])
    }
    md = "---\n"
    md += json.dumps(frontmatter, indent=2).replace('{', '').replace('}', '') + "\n---\n\n"
    md += f"# {meta.get('title', '')}\n\n"
    md += f"{meta.get('description', '')}\n"
    return md

def main():
    url = sys.argv[1]
    if 'youtube.com' in url or 'youtu.be' in url:
        meta = extract_youtube_metadata(url)
    else:
        meta = extract_general_metadata(url)
    md = to_obsidian_markdown(meta)
    print(md)

if __name__ == "__main__":
    main()
