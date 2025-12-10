import requests
url = "https://financialmodelingprep.com/stable/income-statement?symbol=GOOGL&apikey=4D6wHCcS8zMkAgJG1LwTyLqBDii8YwZy"
print('Requesting:', url)
try:
    r = requests.get(url, timeout=10)
    print('Status code:', r.status_code)
    print('Content-Type:', r.headers.get('Content-Type'))
    text = r.text
    if not text:
        print('Empty response body')
    else:
        print('Body (first 1000 chars):')
        print(text[:1000])
    try:
        j = r.json()
        print('\nParsed JSON type:', type(j))
        # If it's a dict with error keys, print them
        if isinstance(j, dict):
            print('JSON keys:', list(j.keys()))
        else:
            print('JSON length:', len(j))
    except Exception as e:
        print('JSON parse error:', e)
except Exception as ex:
    print('Request failed:', ex)
