import argparse
import os
import smtplib
import sys
from datetime import datetime
from email.message import EmailMessage
from github import Github

SEARCH_QUERIES = [
    'topic:cybersecurity language:Python',
    'topic:machine-learning language:Python',
    'topic:artificial-intelligence language:Python',
    'topic:ai-learning language:Python'
]

GITHUB_TOKEN_ENV = 'GITHUB_TOKEN'
LEGACY_GITHUB_TOKEN_ENV = None
DEFAULT_RESULTS_FILE = 'search_results.md'


def get_github_client(token=None):
    github_token = token or os.getenv(GITHUB_TOKEN_ENV) or os.getenv(LEGACY_GITHUB_TOKEN_ENV)
    if not github_token:
        print(f'Error: provide a GitHub Personal Access Token via --token or set the {GITHUB_TOKEN_ENV} environment variable.')
        sys.exit(1)
    return Github(github_token)


def search_repositories(client, query, max_results=10):
    print(f'Searching GitHub for: {query}')
    return client.search_repositories(query=query, sort='stars', order='desc')[:max_results]


def format_repository(repo):
    name = repo.full_name
    description = repo.description or 'No description'
    stars = repo.stargazers_count
    url = repo.html_url
    return f'- **[{name}]({url})** — ⭐ {stars}\n  - {description}'


def build_output(repos):
    lines = [
        '# GitHub Repository Search Results',
        f'Date: {datetime.utcnow().isoformat()} UTC',
        '',
        f'**Topics:** {", ".join(SEARCH_QUERIES)}',
        '',
    ]
    if not repos:
        lines.append('No repositories matched the search criteria.')
    else:
        for repo in repos:
            lines.append(format_repository(repo))
    return '\n'.join(lines) + '\n'


def save_results(file_path, content):
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'Saved results to {file_path}')


def send_email(recipient, subject, body):
    smtp_server = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
    smtp_port = int(os.getenv('SMTP_PORT', '587'))
    smtp_user = os.getenv('SMTP_USER')
    smtp_password = os.getenv('SMTP_PASSWORD')

    if not smtp_user or not smtp_password:
        print('Error: SMTP_USER and SMTP_PASSWORD environment variables must be set to send email.')
        sys.exit(1)

    message = EmailMessage()
    message['Subject'] = subject
    message['From'] = smtp_user
    message['To'] = recipient
    message.set_content(body)

    with smtplib.SMTP(smtp_server, smtp_port, timeout=30) as smtp:
        smtp.starttls()
        smtp.login(smtp_user, smtp_password)
        smtp.send_message(message)

    print(f'Sent results to {recipient}')


def parse_args():
    parser = argparse.ArgumentParser(description='Search GitHub repositories with PyGithub.')
    parser.add_argument('--token', '-t', help='GitHub Personal Access Token. Falls back to the GITHUB_TOKEN environment variable.')
    parser.add_argument('--output', '-o', default=DEFAULT_RESULTS_FILE, help=f'Output markdown file path. Default: {DEFAULT_RESULTS_FILE}')
    parser.add_argument('--email', '-e', help='Send the results file to this email address.')
    return parser.parse_args()


def main():
    args = parse_args()
    client = get_github_client(token=args.token)

    all_repos = []
    seen_ids = set()
    for query in SEARCH_QUERIES:
        repos = search_repositories(client, query)
        for repo in repos:
            if repo.id in seen_ids:
                continue
            seen_ids.add(repo.id)
            all_repos.append(repo)
            print(format_repository(repo))

    output = build_output(all_repos)
    save_results(args.output, output)

    if args.email:
        send_email(args.email, 'GitHub Repository Scan Results', output)


if __name__ == '__main__':
    main()
