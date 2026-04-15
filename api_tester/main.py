import requests

def main():
    """GitHub Api tester using request library"""
    url="https://api.github.com/users/github"
    response=requests.get(url)
    print(f"status code {response.status_code}")
    if response.status_code==200:
        data=response.json()
        print(f"Username {data['name']}")
        print(f"repositories{data['public_repos']}")
        


if __name__=="__main__":
    main()