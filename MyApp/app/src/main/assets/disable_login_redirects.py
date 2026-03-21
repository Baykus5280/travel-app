#!/usr/bin/env python3
import os, shutil, re, sys

root = '.'
patterns = [
    r'login\\.html',
    r'location\\.href\\s*=\\s*[\'"]login\\.html[\'"]',
    r'window\\.location\\.href\\s*=\\s*[\'"]login\\.html[\'"]',
    r'location\\.replace\\(\\s*[\'"]login\\.html[\'"]\\s*\\)',
    r'window\\.location\\s*=\\s*[\'"]login\\.html[\'"]'
]

# file extensions we will comment safely for
js_ext = {'.js', '.mjs'}
html_ext = {'.html', '.htm'}
others = {'.css', '.ts'}

modified = []

for dirpath, dirs, files in os.walk(root):
    # skip node_modules/ngrok etc
    if '.git' in dirpath.split(os.sep): continue
    for fname in files:
        path = os.path.join(dirpath, fname)
        try:
            ext = os.path.splitext(fname)[1].lower()
            # only text files
            if ext not in js_ext and ext not in html_ext and ext not in others and ext != '':
                continue
            with open(path, 'r', encoding='utf-8', errors='replace') as f:
                lines = f.readlines()
        except Exception:
            continue

        changed = False
        new_lines = []
        for ln in lines:
            if any(re.search(p, ln) for p in patterns):
                # create backup if not yet
                if not os.path.exists(path + '.bak'):
                    shutil.copy2(path, path + '.bak')
                changed = True
                # comment the line based on extension
                if ext in js_ext or ext in others:
                    # don't double-comment
                    if ln.lstrip().startswith('//'):
                        new_lines.append(ln)
                    else:
                        new_lines.append('// [login-redirect-disabled] ' + ln)
                elif ext in html_ext:
                    # wrap in html comment
                    if ln.strip().startswith('<!--'):
                        new_lines.append(ln)
                    else:
                        new_lines.append('<!-- [login-redirect-disabled] ' + ln.rstrip() + ' -->\n')
                else:
                    new_lines.append('// [login-redirect-disabled] ' + ln)
            else:
                new_lines.append(ln)
        if changed:
            with open(path, 'w', encoding='utf-8') as f:
                f.writelines(new_lines)
            modified.append(path)

# ensure auth.js is safe (if exists, replace with stub but keep .bak)
auth_path = os.path.join(root, 'auth.js')
if os.path.exists(auth_path):
    if not os.path.exists(auth_path + '.bak'):
        shutil.copy2(auth_path, auth_path + '.bak')
    with open(auth_path, 'w', encoding='utf-8') as f:
        f.write("// auth disabled by disable_login_redirects.py\n// no-op auth shim\n")

# ensure login.html exists (empty harmless page) to avoid 404 spam
login_path = os.path.join(root, 'login.html')
if not os.path.exists(login_path):
    with open(login_path, 'w', encoding='utf-8') as f:
        f.write("<!doctype html><html><head><meta charset='utf-8'><title>Login disabled</title></head><body><h1>Login is disabled</h1></body></html>\n")

print('Modified files:')
for m in modified:
    print(' -', m)
print('auth.js replaced with stub (if existed).')
print('login.html ensured (created if missing).')
