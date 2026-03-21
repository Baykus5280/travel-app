#!/bin/bash
set -e
echo "PWD: $(pwd)"
echo "---- ls -la ----"; ls -la
echo "---- ls cities ----"; ls -la cities || true
echo "---- countries.json ----"; sed -n '1,200p' countries.json || true
python3 - <<PY
import json
import sys
try:
  with open('countries.json','r',encoding='utf-8') as f:
    json.load(f)
  print('countries.json: VALID')
except Exception as e:
  print('countries.json: INVALID ->',e)
for f in __import__('glob').glob('cities/*.json'):
  try:
    json.load(open(f,'r',encoding='utf-8'))
    print(f, 'OK')
  except Exception as e:
    print(f, 'JSON ERROR ->', e)
PY
echo "---- curl countries.json ----"
curl -s -I http://127.0.0.1:5000/countries.json || echo "curl failed"
echo "---- curl cities/paris.json ----"
curl -s -I http://127.0.0.1:5000/cities/paris.json || echo "curl failed"
echo "---- check server process ----"
ps aux | grep -E 'python|server.py' | grep -v grep || true
echo "Done"
