import os
import sys
from github import Github

SEARCH_QUERIES = [
    'topic:cybersecurity language:Python',
    'topic:machine-learning language:Python',
    'topic:artificial-intelligence language:Python',
    'topic:ai-learning language:Python'
]

GITHUB_TOKEN_ENV = 'GITHUB_TOKEN'


def get_github_client():
    token = os.getenv(GITHUB_TOKEN_ENV)
    if not token:
        print(f'Error: set the {GITHUB_TOKEN_ENV} environment variable with a GitHub Personal Access Token.')
        sys.exit(1)
    return Github(token)


def search_repositories(client, query, max_results=10):
    print(f'Searching GitHub for: {query}')
    return client.search_repositories(query=query, sort='stars', order='desc')[:max_results]


def print_repository(repo):
    print(f'Name: {repo.full_name}')
    print(f'Description: {repo.description or 'No description'}')
    print(f'Stars: {repo.stargazers_count}')
    print(f'URL: {repo.html_url}')
    print('-' * 60)


def main():
    client = get_github_client()
    for query in SEARCH_QUERIES:
        repos = search_repositories(client, query)
        for repo in repos:
            print_repository(repo)


if __name__ == '__main__':
    main()
