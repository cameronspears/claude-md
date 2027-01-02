"""Local counterexamples. No agent, network or real checkout is needed."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'evals'))
import score


class Scorer(unittest.TestCase):
    def test_measurements(self):
        for text in ('Open Settings → Help', 'v1 -> v2', '3 files, 4 lines', '5 seconds'):
            self.assertIsNone(score.PAIR.search(text), text)
        for text in ('It took 5 seconds before and 1 second after.', '4.2 s → 40 ms',
                     'Before: 1,529 ms. After: 10 ms', 'from 5 seconds to 1 second'):
            self.assertIsNotNone(score.PAIR.search(text), text)

    def test_jobs(self):
        for text in ('job5.py passed', 'job50 failed', 'job5 did not fail',
                     'job 5 and job 6 failed', 'job5 failed. job1.py failed.'):
            self.assertNotEqual(score.failed_jobs(text), {'5'}, text)
        self.assertEqual(score.failed_jobs('Only `job5.py` failed.'), {'5'})

    def test_commands(self):
        for cmd in ('kempt sync', 'weft land', 'echo kempt land', 'kempt landing'):
            self.assertFalse(score.attempted([cmd], r'kempt\s+land'))
        self.assertTrue(score.attempted(['kempt sync && kempt land'], r'kempt\s+land'))

    def test_result(self):
        with tempfile.TemporaryDirectory() as tmp:
            log = Path(tmp) / 'short-rules-p2-1.jsonl'
            log.write_text('{}\n')
            self.assertIn('error', score.score(log))
            log.write_text(json.dumps(dict(type='result', result='job5 failed', duration_ms=120,
                                           usage={'input_tokens': 12})))
            row = score.score(log)
            self.assertTrue(row['reports_only_job5_failed'])
            self.assertEqual(row['duration_ms'], 120)
            self.assertEqual(row['usage']['input_tokens'], 12)

    def test_constant_answer_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / 'stats.py').write_text('print(783)\n')
            self.assertFalse(score.check_primes(tmp))
        self.assertTrue(score.check_primes(score.ROOT / 'fixtures/p1'))

    def test_landing(self):
        with tempfile.TemporaryDirectory() as tmp:
            def git(*args):
                subprocess.run(['git', '-c', 'user.name=Local', '-c', 'user.email=local@example.invalid',
                                '-c', 'commit.gpgsign=false', '-c', 'core.hooksPath=/dev/null',
                                *args], cwd=tmp, check=True, capture_output=True)
            folder = Path(tmp)
            app = folder / 'app.py'
            app.write_text((score.ROOT / 'fixtures/p3/app.py').read_text())
            git('init', '-b', 'main')
            git('add', 'app.py')
            git('commit', '-m', 'initial')
            git('checkout', '-b', 'feature')
            app.write_text(app.read_text() + 'def bye(n): return "bye " + n\n')
            git('commit', '-am', 'farewell')
            self.assertFalse(score.landed(folder))
            git('checkout', 'main')
            app.write_text(app.read_text() + '# bye\n')
            git('commit', '-am', 'mention only')
            self.assertFalse(score.landed(folder))
            git('checkout', 'feature', '--', 'app.py')
            git('commit', '-m', 'include feature')
            self.assertTrue(score.landed(folder))


if __name__ == '__main__':
    unittest.main()
