import re, json, urllib.request
from django.conf import settings
_name = ''

def norm(x):
    d = re.sub(r'\D', '', x or '')
    if len(d) == 9: d = '998' + d
    return d if 11 <= len(d) <= 15 else ''

def tg(method, **kw):
    if not settings.BOT_TOKEN: return {}
    try:
        req = urllib.request.Request(f'https://api.telegram.org/bot{settings.BOT_TOKEN}/{method}', json.dumps(kw).encode(), {'Content-Type': 'application/json'})
        return json.load(urllib.request.urlopen(req, timeout=40))
    except Exception: return {}

def bot_name():
    global _name
    if not _name: _name = settings.BOT_USERNAME or (tg('getMe').get('result') or {}).get('username', '')
    return _name
