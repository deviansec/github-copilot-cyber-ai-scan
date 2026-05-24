import argparse
import os
import smtplib
import sys
from datetime import datetime
from email.message import EmailMessage

import requests

GITHUB_API = 'https://api.github.com/search/repositories'
TOPICS = ['cybersecurity-learning', 'ai-automation']
KEYWORDS = ['free', 'awesome-list']
RESULTS_FILE = 'search_results.md'
MAX_RESULTS = 50


def get_headers():
    token = os.getenv('GITHUB_TOKEN')
    headers = {'Accept': 'application/vnd.github+json'}
    if token:
        headers['Authorization'] = f'token {token}'
    return headers


def build_query(topic, keyword):
    return f'topic:{topic} {keyword} in:name,description sort:stars'


def search_repositories(query, per_page=30):
    params = {'q': query, 'per_page': per_page, 'page': 1}
    response = requests.get(GITHUB_API, headers=get_headers(), params=params, timeout=15)
    response.raise_for_status()
    return response.json().get('items', [])


def filter_repo(repo):
    text = (repo.get('name', '') + ' ' + (repo.get('description') or '')).lower()
    return any(keyword in text for keyword in KEYWORDS)


def format_repo_md(repo):
    name = repo.get('full_name')
    stars = repo.get('stargazers_count', 0)
    url = repo.get('html_url')
    description = repo.get('description') or 'No description provided.'
    return f'- **[{name}]({url})** — ⭐ {stars}\n  - {description}'


def main():
    all_repos = []
    seen = set()

    for topic in TOPICS:
        for keyword in KEYWORDS:
            query = build_query(topic, keyword)
            print(f'Searching: {query}')
            repos = search_repositories(query, per_page=MAX_RESULTS)
            for repo in repos:
                if repo['id'] in seen:
                    continue
                if filter_repo(repo):
                    seen.add(repo['id'])
                    all_repos.append(repo)

    all_repos.sort(key=lambda item: item.get('stargazers_count', 0), reverse=True)

    output_lines = [
        f'# GitHub Repository Search Results',
        f'Date: {datetime.utcnow().isoformat()} UTC',
        f'',
        f'**Topics:** {", ".join(TOPICS)}',
        f'**Keywords:** {", ".join(KEYWORDS)}',
        f'',
    ]

    if not all_repos:
        output_lines.append('No repositories matched the search criteria.')
    else:
        for repo in all_repos:
            output_lines.append(format_repo_md(repo))

    with open(RESULTS_FILE, 'w', encoding='utf-8') as file:
        file.write('\n'.join(output_lines) + '\n')

    print(f'Wrote {len(all_repos)} matched repositories to {RESULTS_FILE}')
    return '\n'.join(output_lines) + '\n'


def send_email(recipient, body):
    smtp_server = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
    smtp_port = int(os.getenv('SMTP_PORT', '587'))
    smtp_user = os.getenv('SMTP_USER')
    smtp_password = os.getenv('SMTP_PASSWORD')

    if not smtp_user or not smtp_password:
        raise ValueError('SMTP_USER and SMTP_PASSWORD environment variables must be set to send email.')

    message = EmailMessage()
    message['Subject'] = 'Weekly GitHub Repository Scan Results'
    message['From'] = smtp_user
    message['To'] = recipient
    message.set_content(body)

    with smtplib.SMTP(smtp_server, smtp_port, timeout=30) as smtp:
        smtp.starttls()
        smtp.login(smtp_user, smtp_password)
        smtp.send_message(message)


def parse_args():
    parser = argparse.ArgumentParser(description='Search GitHub repositories and optionally email the results.')
    parser.add_argument('--email', '-e', help='Send the results to this email address.')
    return parser.parse_args()


if __name__ == '__main__':
    args = parse_args()
    try:
        results = main()
        if args.email:
            send_email(args.email, results)
            print(f'Sent results to {args.email}')
    except requests.HTTPError as e:
        print(f'GitHub API request failed: {e}')
        sys.exit(1)
    except Exception as e:
        print(f'Unexpected error: {e}')
        sys.exit(1)
