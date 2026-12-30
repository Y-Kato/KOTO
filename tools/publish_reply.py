"""Post merged Discussion replies. Run by .github/workflows/publish-reply.yml.

    python3 tools/publish_reply.py REPLY_ID [REPLY_ID ...]
    python3 tools/publish_reply.py --dry-run REPLY_ID
    python3 tools/publish_reply.py --check

A reply is research/replies/YYYY-MM-DD-discussion-N.txt. N is the Discussion number
and the whole file is the Markdown body. --check validates every draft without posting.
"""
import os
import re
import sys

from publish_trial import LIMIT, ROOT, graphql

REPLIES = ROOT / 'research/replies'
NAME = re.compile(r'\d{4}-\d{2}-\d{2}-discussion-([1-9]\d*)', re.A)


def compose(reply, repo, commit):
    """Return the Discussion number and the comment body."""
    match = NAME.fullmatch(reply)
    if not match:
        raise SystemExit(f'Unexpected reply name: {reply!r}')
    text = (REPLIES / f'{reply}.txt').read_text(encoding='utf-8').strip()
    if not text or len(text) > LIMIT:
        raise SystemExit(f'{reply}: the body must have 1 to {LIMIT} characters')
    source = f'https://github.com/{repo}/blob/{commit}/research/replies/{reply}.txt'
    intro = (f'<!-- koto-reply:{reply} -->\n> Posted automatically from a [merged draft]({source}). '
             'The text names its author. / マージされた下書きを自動で投稿しています。書き手は本文をご覧ください。\n\n')
    return int(match[1]), intro + text + '\n'


def post(reply, number, body, owner, name):
    found = graphql('''query($owner:String!,$name:String!,$number:Int!){repository(owner:$owner,name:$name){
        discussion(number:$number){id comments(last:100){nodes{body url viewerDidAuthor}}}}}''',
                    owner=owner, name=name, number=number)['repository']['discussion']
    marker = f'<!-- koto-reply:{reply} -->'
    # Only our own comment counts: anyone can type the marker.
    old = next((c['url'] for c in found['comments']['nodes']
                if c['viewerDidAuthor'] and marker in c['body']), None)
    if old:
        print(reply, 'already posted:', old)
        return
    made = graphql('''mutation($id:ID!,$body:String!){
        addDiscussionComment(input:{discussionId:$id,body:$body}){comment{url}}}''', id=found['id'], body=body)
    print(reply, 'posted:', made['addDiscussionComment']['comment']['url'])


def main(args):
    repo = os.environ.get('GITHUB_REPOSITORY', 'Y-Kato/KOTO')
    commit = os.environ.get('GITHUB_SHA', 'master')
    if args == ['--check']:
        files = sorted(REPLIES.iterdir()) if REPLIES.is_dir() else []
        for path in files:
            if path.suffix != '.txt':
                raise SystemExit(f'Unexpected file: research/replies/{path.name}')
            compose(path.stem, repo, commit)
        print(f'{len(files)} replies, 0 problems')
        return
    dry = args[:1] == ['--dry-run']
    # Validate every draft before posting any of them.
    posts = [(r, *compose(r, repo, commit)) for r in args[dry:]]
    for reply, number, body in posts:
        if dry:
            print(f'Discussion #{number}', body, sep='\n\n')
        else:
            post(reply, number, body, *repo.split('/'))


if __name__ == '__main__':
    main(sys.argv[1:])
