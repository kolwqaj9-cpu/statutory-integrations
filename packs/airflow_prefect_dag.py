from datetime import datetime
def check():
    import urllib.request
    return urllib.request.urlopen('https://determinationdata.com/agents.json', timeout=20).status
if __name__ == '__main__':
    print(datetime.utcnow().isoformat(), 'agents.json', check())
