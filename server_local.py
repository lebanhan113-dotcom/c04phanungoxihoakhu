#!/usr/bin/env python3
"""Optional LAN-only educational result collector, Python 3.9+, SQLite stdlib.

Students: anonymous visit counters or opted-in identified submissions.
Teachers: password-token-protected statistics / exports. Not a public-internet LMS.
"""
import argparse
import hmac
import json
import os
import sqlite3
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

MAX_BODY = 150_000
MODES = {'game', 'practice', 'exam', 'truefalse'}

def utc_now():
    return datetime.now(timezone.utc).isoformat(timespec='seconds')

def db_conn(dbpath):
    c = sqlite3.connect(dbpath, timeout=20)
    c.execute('PRAGMA busy_timeout=20000')
    c.execute('PRAGMA journal_mode=WAL')
    return c

def initialize(dbpath):
    Path(dbpath).parent.mkdir(parents=True, exist_ok=True)
    with db_conn(dbpath) as c:
        c.execute('CREATE TABLE IF NOT EXISTS visits (id INTEGER PRIMARY KEY AUTOINCREMENT, client_id TEXT NOT NULL, visited_at TEXT NOT NULL)')
        c.execute('CREATE INDEX IF NOT EXISTS idx_visits_client ON visits(client_id)')
        c.execute('''CREATE TABLE IF NOT EXISTS attempts (
            attempt_id TEXT PRIMARY KEY, student_name TEXT NOT NULL, class_name TEXT NOT NULL,
            student_key TEXT NOT NULL, mode TEXT NOT NULL, game_id TEXT NOT NULL,
            correct_count INTEGER NOT NULL, total_count INTEGER NOT NULL, score REAL NOT NULL,
            elapsed INTEGER NOT NULL, submitted_at TEXT NOT NULL, received_at TEXT NOT NULL,
            rows_json TEXT NOT NULL)''')
        c.execute('CREATE INDEX IF NOT EXISTS idx_attempts_student ON attempts(student_key)')
        c.execute('CREATE INDEX IF NOT EXISTS idx_attempts_mode ON attempts(mode)')

def app_handler(dbpath, admin_token):
    class Handler(BaseHTTPRequestHandler):
        server_version = 'Hoa10EduLAN/1.0'
        def log_message(self, fmt, *args):
            print('%s %s' % (self.address_string(), fmt % args), flush=True)
        def send_api_headers(self, status=200, type_='application/json; charset=utf-8'):
            self.send_response(status)
            self.send_header('Content-Type', type_)
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
            self.send_header('Access-Control-Max-Age', '3600')
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.end_headers()
        def respond(self, status, obj):
            blob = json.dumps(obj, ensure_ascii=False).encode('utf-8')
            self.send_api_headers(status)
            self.wfile.write(blob)
        def do_OPTIONS(self):
            self.send_api_headers(204)
        def is_admin(self):
            h = self.headers.get('Authorization', '')
            return hmac.compare_digest(h, 'Bearer ' + admin_token)
        def read_payload(self):
            try:
                n = int(self.headers.get('Content-Length', '-1'))
                if not 0 < n <= MAX_BODY:
                    return None
                d = json.loads(self.rfile.read(n).decode('utf-8'))
                return d if isinstance(d, dict) else None
            except (ValueError, UnicodeError, json.JSONDecodeError):
                return None
        def do_POST(self):
            path = urlsplit(self.path).path
            if path not in ['/api/visit', '/api/result']:
                return self.respond(404, {'error':'Not found'})
            data = self.read_payload()
            if data is None:
                return self.respond(400, {'error':'Invalid JSON or large request'})
            if path == '/api/visit':
                visitor = str(data.get('clientId') or '').strip()
                if not 6 <= len(visitor) <= 128:
                    return self.respond(400, {'error':'Invalid visitor id'})
                with db_conn(dbpath) as c:
                    c.execute('INSERT INTO visits(client_id,visited_at) VALUES (?,?)', (visitor,utc_now()))
                return self.respond(200, {'ok':True})
            ident = data.get('student') or {}
            if not isinstance(ident, dict):
                return self.respond(400, {'error':'Invalid identity'})
            name = str(ident.get('name') or '').strip()
            cls = str(ident.get('className') or '').strip()
            attempt = str(data.get('id') or '').strip()
            mode = str(data.get('mode') or '')
            if not (2 <= len(name) <= 80 and 2 <= len(cls) <= 40 and 4 <= len(attempt) <= 120 and mode in MODES):
                return self.respond(400, {'error':'Invalid name, class, attempt or mode'})
            try:
                total = int(data.get('total'))
                correct = int(data.get('correct'))
                elapsed = int(data.get('elapsed') or 0)
                score = float(data.get('score') or 0)
            except (TypeError,ValueError):
                return self.respond(400, {'error':'Invalid score'})
            if not (0 <= correct <= total <= 120 and 0 <= score <= total * 10 and 0 <= elapsed <= 24*3600):
                return self.respond(400, {'error':'Score outside valid range'})
            rows = data.get('rows') or []
            if not isinstance(rows,list) or len(rows) > 120:
                return self.respond(400, {'error':'Invalid answer rows'})
            rows_json=json.dumps(rows,ensure_ascii=False)
            if len(rows_json) > 100_000:
                return self.respond(400, {'error':'Answer rows too large'})
            # Identity key is not an authenticated school ID; namesakes in one class may be merged.
            key=(cls.strip().casefold()+'::'+name.strip().casefold())
            with db_conn(dbpath) as c:
                cur=c.execute('''INSERT OR IGNORE INTO attempts
                  (attempt_id,student_name,class_name,student_key,mode,game_id,correct_count,total_count,score,elapsed,submitted_at,received_at,rows_json)
                  VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)''',
                  (attempt,name,cls,key,mode,str(data.get('gameId') or '')[:40],correct,total,score,elapsed,
                   str(data.get('when') or utc_now())[:45],utc_now(),rows_json))
                created=cur.rowcount > 0
            return self.respond(200, {'ok':True,'created':created,'id':attempt})
        def do_GET(self):
            path = urlsplit(self.path).path
            if path == '/health':
                return self.respond(200, {'ok':True,'service':'Hoa 10 – local classroom storage','utc':utc_now()})
            if path not in ['/api/stats','/api/export']:
                return self.respond(404, {'error':'Not found'})
            if not self.is_admin():
                return self.respond(403, {'error':'Access denied'})
            with db_conn(dbpath) as c:
                if path == '/api/export':
                    rr=c.execute('''SELECT attempt_id,student_name,class_name,mode,game_id,correct_count,total_count,score,elapsed,submitted_at,received_at,rows_json
                      FROM attempts ORDER BY received_at DESC LIMIT 10000''').fetchall()
                    return self.respond(200, {'type':'chem10-server-export','exportedAt':utc_now(), 'attempts':[
                        {'id':r[0], 'studentName':r[1], 'className':r[2], 'mode':r[3], 'gameId':r[4],
                         'correct':r[5], 'total':r[6], 'score':r[7], 'elapsed':r[8],
                         'when':r[9], 'receivedAt':r[10], 'rows':json.loads(r[11])} for r in rr]})
                visits=c.execute('SELECT COUNT(*), COUNT(DISTINCT client_id) FROM visits').fetchone()
                attempts=c.execute('SELECT COUNT(*) FROM attempts').fetchone()[0]
                participants=c.execute('SELECT COUNT(DISTINCT student_key) FROM attempts').fetchone()[0]
                tests=c.execute("SELECT COUNT(*),COUNT(DISTINCT student_key) FROM attempts WHERE mode IN ('exam','truefalse')").fetchone()
                byclass=c.execute('SELECT class_name,COUNT(DISTINCT student_key),COUNT(*) FROM attempts GROUP BY class_name ORDER BY COUNT(*) DESC LIMIT 80').fetchall()
                recent=c.execute('''SELECT submitted_at,student_name,class_name,mode,game_id,score,total_count,correct_count
                    FROM attempts ORDER BY received_at DESC LIMIT 100''').fetchall()
            return self.respond(200, {'visits':visits[0], 'uniqueVisitors':visits[1],
             'attempts':attempts,'participants':participants,'testAttempts':tests[0], 'testParticipants':tests[1],
             'byClass':[{'className':r[0],'students':r[1],'attempts':r[2]} for r in byclass],
             'recent':[{'when':r[0],'studentName':r[1],'className':r[2],'mode':r[3],
                        'gameId':r[4],'score':r[5],'total':r[6],'correct':r[7]} for r in recent]})
    return Handler

def main():
    parser=argparse.ArgumentParser(description='Optional LAN classroom result storage for Hoa 10 WebApp')
    parser.add_argument('--host', default='127.0.0.1',help='127.0.0.1 (this computer), or 0.0.0.0 (LAN)')
    parser.add_argument('--port', type=int, default=8765)
    parser.add_argument('--db',default=str(Path(__file__).parent/'hoa10_ketqua.sqlite3'))
    args=parser.parse_args()
    token=os.environ.get('CHEM_ADMIN_TOKEN','')
    if len(token)<12:
        parser.error('Set environment variable CHEM_ADMIN_TOKEN to a long private string (12+ chars)')
    initialize(args.db)
    print('Luu ket qua tai:',Path(args.db).resolve(),flush=True)
    print('Server:',f'http://{args.host}:{args.port}','| Ctrl+C to stop',flush=True)
    if args.host=='0.0.0.0':
        print('LAN only. Use HTTPS + proper authentication before Internet deployment.',flush=True)
    ThreadingHTTPServer((args.host,args.port),app_handler(args.db,token)).serve_forever()

if __name__ == '__main__':
    main()
