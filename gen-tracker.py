#!/usr/bin/env python3
"""Regenerate notion-tracker-import.csv + maang-prep-tracker initial-tasks.json from MAANG-CRACK-SCHEDULE.md.

Day rows (`| **Mon** | A | B | Practice |`) are matched in order to the existing tracker rows;
date/sprint/week/status/priority/notes are kept, content columns are rebuilt from the schedule.
Run: python3 gen-tracker.py   (add --check to only verify, exit 1 on drift)
"""
import csv, io, json, re, sys

MD, CSV, JSON = 'MAANG-CRACK-SCHEDULE.md', 'notion-tracker-import.csv', 'maang-prep-tracker/src/data/initial-tasks.json'
DAYS = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')
# block times, kept in one place so the tracker text matches the timetable in the schedule
WEEKDAY = ('6:00-7:00 AM', '7:00-8:30 AM', '8:00-9:00 PM', '9:00-9:45 PM')
WEEKEND = ('7:00-8:30 AM', '8:45-10:45 AM', '11:00 AM-12:30 PM', '2:00-3:30 PM')
HEADER = ['Task Name', 'Date', 'Sprint', 'Week', 'Phase / Repos', 'DSA Track (Striver A2Z)',
          'Morning Session', 'Evening Session', 'Status', 'Priority', 'Notes & Review']


def day_rows(md):
    for line in md.splitlines():
        m = re.match(r'\| \*\*(?:(Mon|Tue|Wed|Thu|Fri|Sat|Sun)\b[^*]*)\*\* \|', line)
        if m and line.count('|') == 5:
            yield m[1], [c.strip() for c in line.strip().strip('|').split('|')][1:]


def build(md, old):
    rows = list(day_rows(md))
    assert len(rows) == len(old), f'{len(rows)} schedule day rows vs {len(old)} tracker rows'
    out = []
    for (dow, (a, b, p)), o in zip(rows, old):
        assert o['Task Name'].startswith(dow), (dow, o['Task Name'])
        t = WEEKEND if dow in ('Sat', 'Sun') else WEEKDAY
        name = o['Task Name'].split(': ', 1)[0]
        out.append({**o,
            'Task Name': f"{name}: {a[:40]}..." if len(a) > 40 else f"{name}: {a}",
            'Phase / Repos': a,
            'DSA Track (Striver A2Z)': p if 'Striver' in p else o['DSA Track (Striver A2Z)'],
            'Morning Session': f"DSA ({t[0]}): {p if 'Striver' in p else o['DSA Track (Striver A2Z)']} | Domain A ({t[1]}): {a}",
            'Evening Session': f"Domain B ({t[2]}): {b} | Practice ({t[3]}): {p}"})
    return out


def main():
    old = [dict(zip(HEADER, r)) for r in list(csv.reader(open(CSV, encoding='utf-8')))[1:]]
    new = build(open(MD, encoding='utf-8').read(), old)
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator='\n')
    w.writerow(HEADER)
    w.writerows([r[h] for h in HEADER] for r in new)
    keys = ['taskName', 'date', 'sprint', 'week', 'phaseRepos', 'dsaTrack', 'morningSession', 'eveningSession', 'status', 'priority', 'notes']
    js = json.dumps([dict(zip(keys, (r[h] for h in HEADER))) for r in new], indent=2, ensure_ascii=False) + '\n'
    if '--check' in sys.argv:
        ok = buf.getvalue() == open(CSV, encoding='utf-8').read() and js == open(JSON, encoding='utf-8').read()
        print('in sync' if ok else 'DRIFT'); sys.exit(0 if ok else 1)
    open(CSV, 'w', encoding='utf-8').write(buf.getvalue())
    open(JSON, 'w', encoding='utf-8').write(js)
    print(f'wrote {len(new)} tasks')


if __name__ == '__main__':
    main()
