#!/usr/bin/env python3
"""Anonymous commit metadata and complete outgoing-object privacy checks."""
import datetime as dt
import gzip
import hashlib
import hmac
import io
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import zipfile
import zlib
import fnmatch
import tarfile
from zoneinfo import ZoneInfo

ZONE = ZoneInfo('America/Los_Angeles')
EMAIL = re.compile(rb'(?<![A-Za-z0-9_.+%-])[A-Za-z0-9_.+%-]{1,128}@[A-Za-z0-9.-]{1,200}\.[A-Za-z]{2,20}')
HOME = re.compile(rb'(?:[A-Za-z]:)?[/\\]{1,2}(?:Users|home)[/\\]{1,2}([^/\\\s\x00\x22\x27<>]+)',re.I)
UTF16_LE = re.compile(rb'(?:[\t\r\n -~]\x00){4,}')
UTF16_BE = re.compile(rb'(?:\x00[\t\r\n -~]){4,}')

def git(*args, data=None):
    return subprocess.check_output(['git', *args], input=data)

_KEY=None
def private_key():
    global _KEY
    if _KEY is None:
        file=Path.home()/'.config/source-privacy/key'
        _KEY=file.read_bytes()
        if len(_KEY)!=32:raise ValueError('invalid private privacy key')
    return _KEY

def fingerprint(value,rules):
    if rules.get('fingerprint_algorithm')=='hmac-sha256-v1':return hmac.new(private_key(),value.lower(),hashlib.sha256).hexdigest()
    return hashlib.sha256(value.lower()).hexdigest()

def policy():
    # Installed copy remains available when an older worktree lacks policy files.
    rules=json.loads(Path(__file__).with_name('policy.json').read_text())
    if rules.get('fingerprint_algorithm')=='hmac-sha256-v1':private_key()
    remote=subprocess.run(['git','remote','get-url','origin'],capture_output=True,text=True)
    if remote.returncode==0:
        url=remote.stdout.strip().removesuffix('.git');name='/'.join(url.replace(':','/').split('/')[-2:])
        for k,v in rules.get('repo_private_paths',{}).get(name,{}).items():rules[k]=v
    return rules

def scoped_content(data,rules,path):
    if path is None:return
    name=os.fsdecode(path)
    known={p for r in rules.get("scoped_tokens",[]) for p in r["paths"]}
    name=next((p for p in known if name==p or name.endswith("/"+p)),name)
    applicable=[r for r in rules.get('scoped_tokens',[]) if name in r['paths']]
    if not applicable:return
    for line in data.splitlines():
        contact=bool(re.search(rb'holder|contact|account|phone|'+ '联系人|持有人|姓名|联系手机|尾号|手机号|绑定'.encode(),line,re.I))
        for r in applicable:
            if ('personal_name' in r['kind'] or 'phone_suffix' in r['kind']) and not contact:continue
            n=r['length']
            starts=[m.start() for m in re.finditer(rb'(?<![A-Za-z0-9_.-])[A-Za-z0-9]',line)]
            for i in starts:
                token=line[i:i+n]
                if fingerprint(token,rules)==r['hash']:
                    raise ValueError('private account or contact field detected')

def identifier_tokens(data,rules,all_names=False):
    records=rules.get('contextual_tokens',[]) if all_names else rules.get('private_identifier_tokens',[])
    targets={r['hash'] for r in records};lengths={r['length'] for r in records}
    if not targets:return
    # A reviewed public brand shares a spelling with a private operator label.
    # Exempt only its complete legal attribution; other occurrences remain checked.
    operator_hashes={r['hash'] for r in records if r['kind']=='private_session_operator'}
    if operator_hashes and b'is a brand of Changzhou Wuwei Technology Co., Ltd.' in data:
        rx=rb'(?<![A-Za-z0-9_.-])([A-Za-z0-9_.-]+)( is a brand of Changzhou Wuwei Technology Co\., Ltd\.)'
        data=re.sub(rx,lambda m:b'[public-brand]'+m[2] if fingerprint(m[1],rules) in operator_hashes else m[0],data)
    for token in re.findall(rb'(?<![A-Za-z0-9_.-])(?=([A-Za-z0-9_.-]+ [A-Za-z0-9_.-]+))',data)+re.findall(rb'[A-Za-z0-9_.-]+',data):
        if len(token) in lengths and fingerprint(token,rules) in targets:raise ValueError('known private identifier detected')

def message_content(data,rules):
    content(data,rules);identifier_tokens(data,rules,all_names=True)

CHECKED=set()
RULE_REFS={}
def content(data,rules,depth=0,path=None):
    if depth>12:raise ValueError('nested archive requires privacy review')
    RULE_REFS[id(rules)]=rules
    key=(id(rules),hashlib.sha256(data).digest(),os.fsdecode(path) if path is not None else None)
    if key in CHECKED:return
    _content(data,rules,depth,path)
    CHECKED.add(key)

def _content(data, rules, depth=0, path=None):
    if data.startswith((b'# v2 git bundle',b'# v3 git bundle',b'PACK\0\0\0\2',b'PACK\0\0\0\3')):raise ValueError('embedded Git history requires separate privacy cleanup')
    scoped_content(data,rules,path)
    if rules.get('fingerprint_algorithm')=='hmac-sha256-v1':
        import base64
        key=private_key()
        if key in data or key.hex().encode() in data or base64.b64encode(key) in data:raise ValueError('private privacy key must never enter Git')
    if rules.get('legacy_fingerprint_tokens'):
        for token in re.findall(rb'(?<![0-9a-f])[0-9a-f]{64}(?![0-9a-f])',data,re.I):
            if fingerprint(token,rules) in rules['legacy_fingerprint_tokens']:raise ValueError('reversible legacy privacy fingerprint detected')
    if b'\0' not in data:identifier_tokens(data,rules)
    if re.search(rb'-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----|\b(?:gh[pousr]_[A-Za-z0-9]{30,255}|github_pat_[A-Za-z0-9_]{40,255}|sk-proj-[A-Za-z0-9_-]{40,255}|AKIA[A-Z0-9]{16})\b',data):
        raise ValueError('credential-shaped sensitive content detected')
    for line in ([] if b'\0' in data or not rules.get('contextual_tokens') else data.splitlines()):
        account=bool(re.search(rb'profile_owner|run_as|\buser\b|Writer|'+ '账户|账号|身份|属主|会话|配置|生命|保护env'.encode(),line,re.I))
        contact=bool(re.search(rb'holder|contact|'+ '联系人|持有人|联系手机|电话尾号|手机号'.encode(),line,re.I))
        if not account and not contact and b'.local' not in line.lower():continue
        candidates=None
        eligible_lengths={r['length'] for r in rules.get('contextual_tokens',[])}
        for rule in rules.get('contextual_tokens',[]):
            kind=rule['kind']
            if 'local_hostname' in kind:
                if b'.local' not in line.lower():continue
            elif not (contact if 'personal_name' in kind else account):continue
            if candidates is None:
                tokens=re.findall(rb'(?<![A-Za-z0-9_.-])(?=([A-Za-z0-9_.-]+ [A-Za-z0-9_.-]+))',line)
                candidates={fingerprint(t,rules) for t in tokens if len(t) in eligible_lengths}
                candidates.update(fingerprint(t,rules) for t in re.findall(rb'[A-Za-z0-9_.-]+',line) if len(t) in eligible_lengths)
            if rule['hash'] in candidates:raise ValueError('known private identity in account/contact context detected')
    if b'@' in data:
        for m in re.finditer(rb'(?<![A-Za-z0-9_.+%-])[A-Za-z0-9_.+%-]{1,128}@',data):
            if fingerprint(m.group(),rules) in rules.get('private_mail_prefix_hashes',[]):raise ValueError('private mailbox prefix detected')
    if b'\x00' in data:
        for rx,encoding in [(UTF16_LE,'utf-16-le'),(UTF16_BE,'utf-16-be')]:
            for match in rx.finditer(data):content(match.group().decode(encoding).encode(),rules,depth+1)
    for token in EMAIL.findall(data) if b'@' in data else []:
        if fingerprint(token,rules) in rules['private_email_hashes']:
            raise ValueError('private email detected')
    lower=data.lower()
    for m in (HOME.finditer(data) if any(x in lower for x in [b'/users/',b'/home/',b'\\users\\',b'\\home\\']) else []):
        if fingerprint(m.group(1),rules) in rules['private_home_hashes']:
            raise ValueError('private home path detected')
    if depth < 12:
        if data.startswith(b'\x1f\x8b'):
            remaining=data
            while remaining.strip(b'\x00'):
                decoder=zlib.decompressobj(31)
                content(decoder.decompress(remaining)+decoder.flush(), rules, depth+1)
                remaining=decoder.unused_data
        elif data.startswith(b'PK\x03\x04'):
            with zipfile.ZipFile(io.BytesIO(data)) as archive:
                for item in archive.infolist():
                    filename(item.filename.encode(), rules)
                    content(item.comment, rules, depth+1)
                    content(archive.read(item), rules, depth+1,path=item.filename)
                content(archive.comment,rules,depth+1)
        elif len(data)>512 and data[257:262]==b'ustar':
            with tarfile.open(fileobj=io.BytesIO(data),mode='r:') as archive:
                for item in archive:
                    filename(item.name.encode(),rules);content(item.linkname.encode(),rules)
                    for token in [item.uname,item.gname]:
                        if fingerprint(token.encode(),rules) in rules['private_home_hashes']:raise ValueError('private archive owner detected')
                    for value in item.pax_headers.values():content(str(value).encode(),rules,depth+1)
                    if item.isfile():content(archive.extractfile(item).read(),rules,depth+1,path=item.name)
        elif data.startswith(b'\x89PNG\r\n\x1a\n'):
            import struct
            offset=8
            while offset+12<=len(data):
                size=struct.unpack('>I',data[offset:offset+4])[0];kind=data[offset+4:offset+8];payload=data[offset+8:offset+8+size]
                if kind==b'zTXt':
                    _,_,rest=payload.partition(b'\x00')
                    if rest and rest[0]==0:content(zlib.decompress(rest[1:]),rules,depth+1)
                elif kind==b'iTXt':
                    _,_,rest=payload.partition(b'\x00')
                    if len(rest)>=2:
                        flag=rest[0];_,_,rest=rest[2:].partition(b'\x00');_,_,text=rest.partition(b'\x00')
                        content(zlib.decompress(text) if flag else text,rules,depth+1)
                offset+=size+12
        elif data.startswith(b'%PDF-'):
            for m in re.finditer(rb'stream\r?\n(.*?)\r?\nendstream', data, re.S):
                try: unpacked=zlib.decompress(m[1])
                except zlib.error: continue
                content(unpacked, rules, depth+1)
    elif data.startswith((b'\x1f\x8b',b'PK\x03\x04')):
        raise ValueError('nested archive requires privacy review')

def ident(raw, rules):
    m = re.fullmatch(rb'(.*?) <(.*?)> (\d+) ([+-]\d{4})', raw.strip())
    if not m: raise ValueError('invalid identity or date')
    if (m[1].decode(),m[2].decode()) != (rules['name'],rules['email']):
        raise ValueError('use the anonymous workspace identity')
    expected=dt.datetime.fromtimestamp(int(m[3]),ZONE).strftime('%z').encode()
    if m[4] != expected: raise ValueError('use America/Los_Angeles for both dates')

CHECKED_FILENAMES=set()
def filename(path,rules):
    cache_key=(id(rules),path)
    if cache_key in CHECKED_FILENAMES:return
    content(path,rules)
    import posixpath
    text=posixpath.normpath(os.fsdecode(path).replace('\\','/')).lstrip('/');content(text.encode(),rules);base=text.rsplit('/',1)[-1]
    if '.git' in text.split('/'):raise ValueError('embedded Git internals must not be uploaded')
    if base=='privacy.key' or text.endswith('.source-privacy/key'):raise ValueError('private privacy key file must stay outside Git')
    if base.startswith('.env') and base not in {'.env.example','.env.sample','.env.template'}:
        raise ValueError('private environment file must not enter Git history')
    if any(fnmatch.fnmatchcase(text,p) for p in rules.get('public_path_patterns',[])):
        CHECKED_FILENAMES.add(cache_key);return
    if any(fnmatch.fnmatchcase(text,p) for p in rules.get('private_path_patterns',[])):
        raise ValueError('local private material must not enter Git history')
    CHECKED_FILENAMES.add(cache_key)

def push_audit(updates, rules):
    # Only the server-advertised old tip of this same ref proves prior publication.
    # New refs and missing bases receive a full audit. Never trust tracking refs.
    for line in updates:
        fields=line.split()
        if len(fields)!=4 or not all(re.fullmatch('(?:[0-9a-f]{40}|[0-9a-f]{64})',x) for x in fields[1::2]):
            raise ValueError('invalid push update')
        tip,base=fields[1::2]
        if set(tip)=={'0'}:continue
        published=set()
        if (fields[2].startswith('refs/heads/') and set(base)!={'0'}
                and subprocess.run(['git','cat-file','-e',base+'^{commit}'],
                                   stderr=subprocess.DEVNULL).returncode==0):
            published=set(git('rev-list',base).decode().splitlines())
        audit([tip],rules,published=published)

def audit(tips, rules, allow_trees=False, *, published=()):
    objects=set(); commits=set(); tags=set();root_trees=set()
    for tip in tips:
        kind=git('cat-file','-t',tip).strip()
        if kind==b'tree' and allow_trees:
            root_trees.add(tip);objects.add(tip)
            for entry in git('ls-tree','-r','-t','-z',tip).split(b'\0'):
                if not entry:continue
                meta,path=entry.split(b'\t',1);mode,typ,oid=meta.split();filename(path,rules)
                if mode==b'160000':raise ValueError('snapshot submodule requires child privacy mapping')
                objects.add(oid.decode())
            continue
        if kind not in (b'commit',b'tag'): raise ValueError('unsupported pushed object')
        current=tip
        while git('cat-file','-t',current).strip()==b'tag':
            if current in tags: break
            tags.add(current)
            raw=git('cat-file','tag',current); header,_,message=raw.partition(b'\n\n')
            content(raw,rules);message_content(message,rules)
            tagger=[line[7:] for line in header.splitlines() if line.startswith(b'tagger ')]
            if not tagger:raise ValueError('annotated tag has no tagger')
            ident(tagger[0],rules)
            current=header.splitlines()[0].split()[1].decode()
        if git('cat-file','-t',current).strip()!=b'commit':raise ValueError('tag does not resolve to a commit')
        commits.update(git('rev-list',current).decode().splitlines())
        for line in git('rev-list','--objects',current).splitlines():
            oid,_,path=line.partition(b' ');objects.add(oid.decode());content(path,rules)
    proc=subprocess.Popen(['git','cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
    try:
        for oid in sorted(objects | commits):
            proc.stdin.write((oid+'\n').encode());proc.stdin.flush()
            header=proc.stdout.readline().split()
            if len(header)!=3:raise ValueError('cannot read outgoing object')
            data=proc.stdout.read(int(header[2]));proc.stdout.read(1)
            if header[1]==b'commit':
                h,_,msg=data.partition(b'\n\n')
                root_trees.add(h.splitlines()[0].split()[1].decode())
                for label in (b'author ',b'committer '):
                    values=[line[len(label):] for line in h.splitlines() if line.startswith(label)]
                    if len(values)!=1:raise ValueError('missing commit identity')
                    if oid not in published:
                        ident(values[0],rules)
                if oid in published:
                    # Existing identities cannot be changed by this update. Still
                    # scan the other headers, message and entire reachable tree.
                    h=b'\n'.join(line for line in h.split(b'\n')
                                 if not line.startswith((b'author ',b'committer ')))
                content(h,rules);message_content(msg,rules)
            elif header[1]==b'tree':content(data,rules)
            elif header[1]==b'blob':
                try:content(data,rules)
                except ValueError as e:raise ValueError(str(e)+' [blob '+oid+']') from e
                if data.startswith(b'version https://git-lfs.github.com/spec/v1\n'):
                    m=re.search(rb'^oid sha256:([a-f0-9]{64})$',data,re.M)
                    if not m:raise ValueError('invalid LFS pointer')
                    oid64=m[1].decode(); common=Path(git('rev-parse','--git-common-dir').decode().strip())
                    media=common/'lfs'/'objects'/oid64[:2]/oid64[2:4]/oid64
                    if not media.is_file():raise ValueError('LFS object missing: fetch it before privacy audit')
                    payload=media.read_bytes()
                    if hashlib.sha256(payload).hexdigest()!=oid64:raise ValueError('LFS payload checksum mismatch')
                    content(payload,rules)
    finally:
        proc.stdin.close();proc.stdout.close();proc.wait()
    scoped_seen=set()
    scoped_paths={p for r in rules.get('scoped_tokens',[]) for p in r['paths']}
    for tree in root_trees:
        for row in git('ls-tree','-r','-z',tree).split(b'\0'):
            if not row:continue
            meta,path=row.split(b'\t',1);mode,kind,oid=meta.split();filename(path,rules)
            key=(path,oid)
            if os.fsdecode(path) in scoped_paths and key not in scoped_seen:
                scoped_seen.add(key);scoped_content(git('cat-file','blob',oid.decode()),rules,path)
    print('Privacy audit passed: %d commits, %d tags, %d objects.'%(len(commits),len(tags),len(objects)))

def main():
    mode=sys.argv[1] if len(sys.argv)>1 else 'audit'
    args=sys.argv[2:]
    if mode in ('audit','push') and args[:1]==['--read-only']:
        args=args[1:]
        # Object inspection on a partial clone must not fetch or update the repository.
        os.environ.update(GIT_OPTIONAL_LOCKS='0',GIT_NO_LAZY_FETCH='1',GIT_ALLOW_PROTOCOL='',GIT_NO_REPLACE_OBJECTS='1')
    if mode=='push' and args:raise ValueError('push accepts only the --read-only option')
    rules=policy()
    if mode=='commit':
        for field in ('GIT_AUTHOR_IDENT','GIT_COMMITTER_IDENT'):ident(git('var',field),rules)
        blobs={}
        for entry in git('ls-files','--stage','-z').split(b'\0'):
            if not entry:continue
            meta,path=entry.split(b'\t',1); mode_bits,oid,stage=meta.split()
            if stage!=b'0':raise ValueError('resolve index conflicts before committing')
            filename(path,rules)
            if mode_bits==b'160000':raise ValueError('submodule requires a separately verified privacy policy')
            blobs.setdefault(oid,[]).append(path)
        proc=subprocess.Popen(['git','cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
        try:
            for oid in blobs:
                proc.stdin.write(oid+b'\n');proc.stdin.flush();header=proc.stdout.readline().split()
                if len(header)!=3 or header[1]!=b'blob':raise ValueError('cannot inspect staged blob')
                data=proc.stdout.read(int(header[2]));proc.stdout.read(1);content(data,rules)
                for path in blobs[oid]:scoped_content(data,rules,path)
        finally:proc.stdin.close();proc.stdout.close();proc.wait()
    elif mode=='message':message_content(Path(sys.argv[2]).read_bytes(),rules)
    elif mode=='push':
        push_audit(sys.stdin,rules)
    elif mode=='audit':audit(args or ['HEAD'],rules,allow_trees=True)
    else:raise ValueError('unknown privacy check mode')

if __name__=='__main__':
    try:main()
    except (ValueError,OSError,EOFError,zlib.error,subprocess.CalledProcessError,gzip.BadGzipFile,zipfile.BadZipFile) as e:
        print('Privacy check blocked: '+str(e)+'. Use git private-commit or python3 .source-privacy/commit.py.',file=sys.stderr)
        sys.exit(1)
