"""Post merged trial reports to Discussions. Run by .github/workflows/publish-trial.yml.

    python3 tools/publish_trial.py TRIAL_ID [TRIAL_ID ...]
    python3 tools/publish_trial.py --dry-run TRIAL_ID
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATEGORY = 'show-and-tell'
LIMIT = 60000  # GitHub allows 65536 characters


def compose(trial, repo, commit):
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}-[a-z0-9-]+', trial):
        raise SystemExit(f'Unexpected trial name: {trial!r}')
    base = f'https://github.com/{repo}/blob/{commit}'
    text = (ROOT / 'jp/research/trials' / trial / 'README.md').read_text(encoding='utf-8')
    title, _, body = text.partition('\n')
    if not title.startswith('# ') or not body.strip():
        raise SystemExit(f'{trial}: the report needs a "# " title and a body')
    source = f'{base}/jp/research/trials/{trial}/README.md'
    if len(body) > LIMIT:
        body = body[:LIMIT].rsplit('\n', 1)[0] + f'\n\n（長いため省略。[全文]({source})）'
    intro = (f'<!-- koto-trial:{trial} -->\n> マージされた試行報告を自動で投稿しています。書き手は本文をご覧ください。\n'
             f'> [記録]({base}/research/trials/{trial}) · [日本語]({source}) · '
             f'[English]({base}/research/trials/{trial}/README.md)\n\n')
    return title[2:].strip(), intro + body.strip() + '\n'


def graphql(query, **variables):
    payload = json.dumps({'query': query, 'variables': variables})
    done = subprocess.run(['gh', 'api', 'graphql', '--input', '-'], input=payload,
                          capture_output=True, text=True, encoding='utf-8')
    if done.returncode:
        raise SystemExit(done.stderr or done.stdout)
    return json.loads(done.stdout)['data']


def main(args):
    dry = args[:1] == ['--dry-run']
    trials = args[dry:]
    repo = os.environ.get('GITHUB_REPOSITORY', 'Y-Kato/KOTO')
    posts = [(t, *compose(t, repo, os.environ.get('GITHUB_SHA', 'master'))) for t in trials]
    if dry or not posts:
        for trial, title, body in posts:
            print(title, body, sep='\n\n')
        return
    owner, name = repo.split('/')
    data = graphql('''query($owner:String!,$name:String!){repository(owner:$owner,name:$name){id
        discussionCategories(first:25){nodes{id slug}}
        discussions(first:100,orderBy:{field:CREATED_AT,direction:DESC}){nodes{body url}}}}''',
                   owner=owner, name=name)['repository']
    category = next(c['id'] for c in data['discussionCategories']['nodes'] if c['slug'] == CATEGORY)
    for trial, title, body in posts:
        marker = f'<!-- koto-trial:{trial} -->'
        old = next((d['url'] for d in data['discussions']['nodes'] if marker in d['body']), None)
        if old:
            print(trial, 'already posted:', old)
            continue
        made = graphql('''mutation($repo:ID!,$cat:ID!,$title:String!,$body:String!){
            createDiscussion(input:{repositoryId:$repo,categoryId:$cat,title:$title,body:$body}){
            discussion{url}}}''', repo=data['id'], cat=category, title=title, body=body)
        print(trial, 'posted:', made['createDiscussion']['discussion']['url'])


if __name__ == '__main__':
    main(sys.argv[1:])
