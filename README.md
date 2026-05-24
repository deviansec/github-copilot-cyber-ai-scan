# GitHub Cybersecurity + AI Repository Scanner

This project searches GitHub for open-source repositories related to `cybersecurity-learning` and `ai-automation`.

## Files

- `main.py` - initial GitHub search script using PyGithub.
- `search_repos.py` - new script using `requests` to search GitHub and write output to Markdown.
- `requirements.txt` - dependency list.
- `.gitignore` - files and folders to ignore.

## Setup

1. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

2. Set your GitHub token:
   ```powershell
   $env:GITHUB_TOKEN = "your_token_here"
   ```

## Run the search script

```powershell
python search_repos.py
```

The results are written to `search_results.md`.

## Send results by email

You can send the generated markdown directly by email:

```powershell
python search_repos.py --email you@example.com
```

The script reads SMTP settings from environment variables:

```powershell
$env:SMTP_SERVER = 'smtp.gmail.com'
$env:SMTP_PORT = '587'
$env:SMTP_USER = 'your_email@example.com'
$env:SMTP_PASSWORD = 'your_smtp_password'
```

## GitHub Actions

A workflow is configured in `.github/workflows/weekly-scan.yml` to run the scanner once a week and automatically commit updated `search_results.md` back to the repository.

## Notes

- The script uses the GitHub Search API and may be subject to rate limits.
- Providing a personal access token improves reliability and increases request limits.
