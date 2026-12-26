"""Run only on your own local practice files. No uploads."""
import subprocess as sp, sys
from pathlib import Path
root=Path(__file__).resolve().parent/'project'
passed=[]
def test(label, ok, hint):
    passed.append(bool(ok))
    print(('[OK] ' if ok else '[TRY] ')+label)
    if not ok: print('  '+hint)
    if not ok:
        print("Try this step, then run the checker again. See HINTS.md if needed.")
        sys.exit(0)
def run(args, data=''):
    try:
        return sp.run([sys.executable,'-B',*args],cwd=root/'src',input=data,
                      text=True,capture_output=True,timeout=8)
    except (OSError,sp.TimeoutExpired): return None
def read(name):
    try: return (root/name).read_text(encoding='utf-8-sig',errors='replace')
    except OSError: return ''
files='src/ride_advisor/main.py src/ride_advisor/__init__.py src/ride_advisor/utils/ride.py src/ride_advisor/utils/__init__.py tests/test_ride.py data/trips.csv README.md requirements.txt .env.example .gitignore'.split()
missing=[f for f in files if not (root/f).is_file()]
test('Lab layout',not missing,'Still needed: '+', '.join(missing))
rules=set(read('.gitignore').split())
test('Practice configuration',rules.issuperset({'.env','.venv/','__pycache__/'}) and 'API_KEY=' in read('.env.example').replace(' ','') and not any('FAKE_CLASSROOM_KEY' in read(f) for f in ('main.py','src/ride_advisor/main.py')),
     'Remove the dummy key. Add API_KEY= to .env.example and the three ignore lines in START.md.')
test('Run instructions', 'ride_advisor.main' in read('README.md') and 'unittest' in read('README.md'),'Document both commands from START.md in project/README.md.')
for km,traffic,ride,total,advice in [('15','high','economy','345.00','starting early'),('100','medium','comfort','1890.00','moderate'),('5','low','premium','200.00','good'),('10','medium','economy','204.00','moderate')]:
    r=run(['-m','ride_advisor.main'],f'{km}\n{traffic}\n{ride}\n')
    ok=r and r.returncode==0 and 'Estimated fare: INR '+total in r.stdout and advice in r.stdout.lower()
    test(f'{km} km / {traffic} / {ride} -> INR {total} + advice',ok,
         'Run the app from project/src. Check the import, original print format and traffic recommendation.')
    if r and r.stderr and not ok: print('  '+r.stderr.strip().splitlines()[-1])
r=run(['-m','unittest','discover','-s','../tests','-v'])
test('Three supplied tests',r and r.returncode==0 and 'Ran 3 tests' in r.stderr,
     'Check tests/test_ride.py imports. Run the test command to see the full error.')
print('\nLocal checks:',sum(passed),'of',len(passed))
print('Ready for the Git step. Review your staged files yourself.' if all(passed) else 'Start with the first TRY. One fix may resolve several messages. Run again anytime.')
