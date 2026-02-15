import csv
import bs4
import requests

jobs_url = "https://realpython.github.io/fake-jobs/" 
response = requests.get(jobs_url)
soup = bs4.BeautifulSoup(response.text)

csvfile = open("jobs.csv", "w")
csvwriter = csv.writer(csvfile)
csvwriter.writerow(["title", "company", "location", "url"])

for div in soup.find_all(name = "div", class_="card-content"):
    title= div.find(name= "h2", class_="title").text.strip()
    company= div.find(name= "h3", class_="company").text.strip()
    location= div.find(name= "p", class_="location").text.strip()
    url = div.find(name= "a", class_="card-footer-item")["href"]
    csvwriter.writerow([title, company, location, url])    