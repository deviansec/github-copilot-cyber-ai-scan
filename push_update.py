import argparse
import subprocess
import sys
from pathlib import Path


def run_command(args, cwd=None):
    result = subprocess.run(args, cwd=cwd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Command failed: {' '.join(args)}")
        print(result.stderr.strip())
        sys.exit(result.returncode)
    return result.stdout.strip()


def main():
    parser = argparse.ArgumentParser(description='Commit and push local repository updates.')
    parser.add_argument('--message', '-m', default='Update project files', help='Commit message to use.')
    parser.add_argument('--remote', default='origin', help='Git remote name to push to.')
    parser.add_argument('--branch', default='main', help='Git branch to push to.')
    parser.add_argument('--path', default='.', help='Path to the git repository. Default is current directory.')
    parser.add_argument('--all', action='store_true', help='Stage all changed files before committing.')
    args = parser.parse_args()

    repo_path = Path(args.path).resolve()
    if not (repo_path / '.git').exists():
        print(f'Error: {repo_path} is not a git repository.')
        sys.exit(1)

    if args.all:
        print('Staging all changes...')
        run_command(['git', 'add', '--all'], cwd=repo_path)

    status = run_command(['git', 'status', '--porcelain'], cwd=repo_path)
    if not status:
        print('No changes to commit.')
    else:
        print('Committing changes...')
        run_command(['git', 'commit', '-m', args.message], cwd=repo_path)

    print(f'Pushing to {args.remote}/{args.branch}...')
    run_command(['git', 'push', args.remote, args.branch], cwd=repo_path)
    print('Push complete.')


if __name__ == '__main__':
    main()
