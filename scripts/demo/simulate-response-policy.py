#!/usr/bin/env python3
"""Deterministic teaching model of an SSH failure policy; no sockets or firewall access."""
import argparse
import json
from collections import defaultdict, deque
from pathlib import Path

WINDOW, THRESHOLD, BAN = 120, 5, 300
TARGET, TEST_IP, ADMIN = '192.168.77.20', '192.168.77.10', '192.168.77.30'
ALLOW = {ADMIN, '127.0.0.1'}

def simulate(events):
    """Count failures by IP; model temporary containment and expiration."""
    failures, bans, timeline = defaultdict(deque), {}, []
    for seconds, src, kind in events:
        expired = [ip for ip, until in bans.items() if seconds >= until]
        for ip in sorted(expired):
            timeline.append({'t_s': bans.pop(ip), 'srcip': ip, 'outcome': 'unblocked'})
            failures[ip].clear()
        if src in bans:
            outcome = 'blocked'
        elif kind != 'failure':
            outcome = 'allowed'
        elif src is None or src in ALLOW:
            outcome = 'observe_only'
        else:
            recent = failures[src]
            while recent and seconds - recent[0] > WINDOW:
                recent.popleft()
            recent.append(seconds)
            if len(recent) >= THRESHOLD:
                bans[src] = seconds + BAN
                outcome = 'threshold_block'
            else:
                outcome = 'failure_logged'
        timeline.append({'t_s': seconds, 'srcip': src, 'event': kind, 'outcome': outcome})
    return timeline

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    out = args.output
    if out.exists() or out.is_symlink():
        parser.error('Choose a new output directory.')
    cases = {
        'repeated_failures': [(t, TEST_IP, 'failure') for t in (0,10,20,30,40)] + [
            (50, TEST_IP, 'connect'), (60, ADMIN, 'connect'), (340, TEST_IP, 'connect')],
        'independent_sources': [(0,'192.168.77.11','failure'), (10,'192.168.77.12','failure'),
            (20,'192.168.77.11','failure'), (30,'192.168.77.12','failure'), (40,'192.168.77.11','failure')],
        'window_expired': [(t,TEST_IP,'failure') for t in (0,121,242,363,484)],
        'trusted_or_missing_origin': [(t,ADMIN,'failure') for t in (0,10,20,30,40)] + [(50,None,'failure')]
    }
    result = {case: simulate(events) for case, events in cases.items()}
    outcomes = [r['outcome'] for r in result['repeated_failures']]
    checks = {
        'threshold_reached': outcomes.count('threshold_block') == 1 and outcomes[:5] == ['failure_logged']*4+['threshold_block'],
        'subsequent_connection_blocked': 'blocked' in outcomes,
        'management_access_preserved': any(r['srcip']==ADMIN and r['outcome']=='allowed' for r in result['repeated_failures']),
        'access_recovers': outcomes[-2:] == ['unblocked','allowed'],
        'independent_sources_not_blocked': all(r['outcome']!='threshold_block' for r in result['independent_sources']),
        'expired_window_not_blocked': all(r['outcome']!='threshold_block' for r in result['window_expired']),
        'trusted_or_missing_origin_not_blocked': all(r['outcome']=='observe_only' for r in result['trusted_or_missing_origin'])
    }
    assert all(checks.values()), checks
    output = {'provenance':'deterministic offline policy model; not output from Wazuh or Fail2Ban',
              'policy':{'failures':THRESHOLD,'window_s':WINDOW,'ban_s':BAN,'target':TARGET},
              'checks':checks,'passed':sum(checks.values()),'total':len(checks),'cases':result}
    out.mkdir(parents=True, exist_ok=False)
    (out/'results.json').write_text(json.dumps(output, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(f"{output['passed']}/{output['total']} checks passed in offline policy simulation.")

if __name__ == '__main__':
    main()
