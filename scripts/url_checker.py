# Write a script that reads a text file of URLs and checks each one for a HTTP response code.
import os
import requests

def check_url():
    scrip_dir = os.path.dirname(os.path.abspath(__file__))
    with open(f"{scrip_dir}/data/urls.txt", 'r') as f:
        for line in f:
            url = line.strip()
            print(url)
            try:
                response = requests.get(url)
                print(response.status_code)
            except requests.exceptions.RequestException as e:
                    print(f'Error occured: {e}')

if __name__ == "__main__":
    check_url()