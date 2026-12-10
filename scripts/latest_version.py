#!/usr/bin/env python3
"""Print the latest stable Nerd Fonts release version from GitHub."""
import json
import os
import re
import time
import urllib.error
import urllib.request

url = 'https://api.github.com/repos/ryanoasis/nerd-fonts/releases/latest'
headers = {'Accept': 'application/vnd.github+json', 'User-Agent': 'Nerdified-Fonts'}
token = os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN')
if token:
    headers['Authorization'] = 'Bearer ' + token

req = urllib.request.Request(url, headers=headers)
for attempt in range(1, 4):
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            release = json.load(response)
        break
    except urllib.error.HTTPError as err:
        if 500 <= err.code < 600 and attempt < 3:
            time.sleep(2 * attempt)
            continue
        raise
    except urllib.error.URLError:
        if attempt < 3:
            time.sleep(2 * attempt)
            continue
        raise
tag = release['tag_name']
if not re.fullmatch(r'v[0-9]+\.[0-9]+\.[0-9]+', tag):
    raise SystemExit(f'Unexpected Nerd Fonts release tag: {tag}')
print(tag[1:])
