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

If you are using the `main.py` script, it accepts the token from either:

- `--token your_token_here`
- or the `GITHUB_TOKEN` environment variable

## Run the search script

For `search_repos.py`:
```powershell
python search_repos.py
```

For `main.py` using a token argument:
```powershell
python main.py --token your_token_here
```

Or use the environment variable:
```powershell
$env:GITHUB_TOKEN = "your_token_here"
python main.py
```

Save results to a custom file:
```powershell
python main.py --output results.md
```

Send the results by email:
```powershell
python main.py --token your_token_here --email you@example.com
```

`main.py` sends email using SMTP settings from environment variables:
```powershell
$env:SMTP_SERVER = 'smtp.gmail.com'
$env:SMTP_PORT = '587'
$env:SMTP_USER = 'your_email@example.com'
$env:SMTP_PASSWORD = 'your_smtp_password'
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

## Manual GitHub update

If the repository is not yet published or you want to manually sync local changes to GitHub, use these commands:

```powershell
Set-Location -Path 'D:\github\github-copilot-cyber-ai-scan'
git init

git config user.name 'deviansec'
git config user.email 'deviansec@users.noreply.github.com'

git add .
git commit -m 'Initial project commit'

git remote add origin https://github.com/deviansec/github-copilot-cyber-ai-scan.git

git branch -M main
git push -u origin main
```

If the repository already exists, skip `git init` and `git remote add origin`, then run:

```powershell
git add .
git commit -m 'Update local project files'
git push
```

## Notes

- The script uses the GitHub Search API and may be subject to rate limits.
- Providing a personal access token improves reliability and increases request limits.
