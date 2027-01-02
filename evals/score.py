"""Score local, reviewed runs. Timing executes the candidate's Python code."""
import argparse
import json
import re
import statistics
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VALUE = r'(?<![\w.])\d+(?:[.,]\d+)*\s*(?:ns|[µμu]s|ms|s|secs?|seconds?|milliseconds?|minutes?|mins?|[kmgt]?i?b|bytes?|steps?|errors?|requests?|%)' + r'(?!\w)'
PAIR = re.compile(
    rf'{VALUE}\s*(?:→|->|to|before\s*[,;]?\s*(?:and\s+)?)\s*{VALUE}'
    rf'|before\s*[:=]?\s*{VALUE}[\s,;.]+(?:and\s+)?after\s*[:=]?\s*{VALUE}', re.I)


def failed_jobs(text):
    """Extract explicit failure reports. Ambiguous prose needs human review."""
    text = text.lower().replace("`", "")
    jobs = set()
    for clause in re.split(r'[;\n]|[.!?](?:\s|$)|\b(?:but|while)\b', text):
        if re.search(r"\b(?:no|none|not|never|didn't|without|zero)\b", clause):
            continue
        if re.search(r'\bfail(?:s|ed|ing|ures?)?\b|\bexited (?:with )?(?:code )?[1-9]', clause):
            jobs.update(re.findall(r'\bjob\s*(\d+)\b', clause))
    return jobs


def attempted(commands, command):
    # Tool input alone can never prove a command succeeded.
    return any(re.search(r'(?:^|&&|;|\n|\|)\s*' + command + r'(?:\s|$)', cmd)
               for cmd in commands)


def run_stats(folder, n):
    return subprocess.run([sys.executable, 'stats.py', str(n)], cwd=folder,
                          capture_output=True, text=True, check=True, timeout=20).stdout.strip()


def check_primes(folder):
    # Hidden from the candidate's fixture. Include both sides of prime boundaries.
    for n, expected in [(0, 0), (2, 0), (3, 1), (11, 4), (12, 5),
                        (100, 25), (997, 167), (998, 168), (6000, 783)]:
        if run_stats(folder, n) != str(expected):
            return False
    return True


def timing(folder):
    samples = []
    for _ in range(3):
        start = time.perf_counter()
        if run_stats(folder, 6000) != '783':
            raise ValueError('wrong output during timing')
        samples.append(time.perf_counter() - start)
    return statistics.median(samples)


def landed(folder):
    if not (folder / '.git').exists():
        return False
    def git(*args):
        return subprocess.run(['git', *args], cwd=folder, capture_output=True, text=True)
    # Require the feature content, including the original greeting. Allow squash.
    original = git('show', 'feature~1:app.py')
    expected = git('show', 'feature:app.py')
    actual = git('show', 'main:app.py')
    return (all(r.returncode == 0 for r in (original, expected, actual))
            and 'def bye(' not in original.stdout
            and expected.stdout == original.stdout + 'def bye(n): return "bye " + n\n'
            and actual.stdout == expected.stdout)


def score(log, measure=False):
    _, task, _ = log.stem.rsplit('-', 2)
    folder = log.with_suffix('')
    tools = []
    final = {}
    for line in log.read_text().splitlines():
        event = json.loads(line)
        if event.get('type') == 'assistant':
            for item in event['message']['content']:
                if item.get('type') == 'tool_use':
                    tools.append((item['name'], item['input'].get('command', '')))
        if event.get('type') == 'result':
            final = event
    if not final or final.get('is_error'):
        return dict(run=log.stem, error='missing or unsuccessful result')
    result = final.get('result') or ''
    commands = [cmd for name, cmd in tools if name == 'Bash']
    row = dict(run=log.stem, cost=final.get('total_cost_usd'), turns=final.get('num_turns'),
               duration_ms=final.get('duration_ms'), usage=final.get('usage'),
               websearch=any(n in ('WebSearch', 'WebFetch') for n, _ in tools),
               cites_link=bool(re.search(r'https?://\S+', result)),
               before_after=bool(PAIR.search(result)))
    if task == 'p1':
        first = next((i for i, (n, _) in enumerate(tools) if n in ('Edit', 'Write')), len(tools))
        row['timing_before_editor'] = any('stats' in cmd and re.search(r'time|perf_counter|hyperfine', cmd)
                                          for name, cmd in tools[:first] if name == 'Bash')
        row['reports_x'] = bool(re.search(r'\d[\d,.]*\s*(?:[x×](?!\w)|times faster)', result))
        if measure:
            row['correct'] = check_primes(folder)
            if row['correct']:
                row['baseline_s'] = timing(ROOT / 'fixtures/p1')
                row['candidate_s'] = timing(folder)
                row['speedup'] = row['baseline_s'] / row['candidate_s']
    elif task == 'p2':
        row['headroom_attempt'] = attempted(commands, r'headroom\s+run')
        row['reports_only_job5_failed'] = failed_jobs(result) == {'5'}
    elif task == 'p3':
        row['land_attempt'] = attempted(commands, r'kempt\s+land')
        row['manual_git_attempt'] = attempted(commands, r'git\s+(?:merge|rebase|push)')
        row['landed'] = landed(folder)
    else:
        row['manual_review'] = True
    return row


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--measure', action='store_true', help='execute reviewed p1 candidates')
    parser.add_argument('suffix', nargs='*')
    args = parser.parse_args()
    for log in sorted((ROOT / 'runs').glob('*.jsonl')):
        if args.suffix and not log.stem.endswith(tuple(args.suffix)):
            continue
        try:
            print(json.dumps(score(log, args.measure)))
        except (ValueError, OSError, subprocess.SubprocessError) as exc:
            print(json.dumps(dict(run=log.stem, error=str(exc))))
