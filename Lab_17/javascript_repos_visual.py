"""
Program: javascript_repos_visual.py
Author: Kenneth Cherry
Purpose: Query GitHub for the most-starred JavaScript repositories and visualize them in a bar chart.
Date: December 16, 2025
"""

import requests
import plotly.express as px

url = "https://api.github.com/search/repositories?q=language:javascript&sort=stars"
headers = {"Accept": "application/vnd.github.v3+json"}
r = requests.get(url, headers=headers)
print("Status code:", r.status_code)

response_dict = r.json()
repo_dicts = response_dict['items']

repo_names, stars, repo_links = [], [], []

for repo_dict in repo_dicts[:30]:
    repo_names.append(repo_dict['name'])
    stars.append(repo_dict['stargazers_count'])
    repo_links.append(repo_dict['html_url'])


fig = px.bar(
    x=repo_names,
    y=stars,
    labels={'x': 'Repository', 'y': 'Stars'},
    title="Most-Starred JavaScript Projects on GitHub"
)

fig.update_layout(xaxis_tickangle=-45)


fig.update_traces(hovertext=repo_links)

fig.show()
