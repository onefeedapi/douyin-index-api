"""Export Douyin keyword scores or related words. Offline unless --live is set."""
import argparse
import csv
import json
import sys
from datetime import date, timedelta
from pathlib import Path
from uuid import uuid4


def request(terms, since, until, related):
    words = [s.strip() for s in terms.split(',')]
    if not 1 <= len(words) <= (1 if related else 5) or any(not w or len(w)>50 for w in words):
        raise ValueError('Use 1–5 comma-separated keywords (one for related), each 1–50 characters')
    end = date.fromisoformat(until)
    if related:
        if since:
            raise ValueError('Related words only use --until')
        return 'douyin.index.keywords.related', dict(keyword=words[0], until=end.isoformat())
    start = date.fromisoformat(since)
    if start > end:
        raise ValueError('Start is after end')
    return 'douyin.index.keywords.history', {
        'keyword' if len(words)==1 else 'keywords': ','.join(words),
        'since': start.isoformat(), 'until': end.isoformat()}


def rows(body, related=False):
    items = (body.get('data') or {}).get('items')
    if not isinstance(items, list):
        raise ValueError('Expected data.items. Check the response and billing receipt.')
    if related:
        fields = ['related_to','keyword','relation','rank','relevance','search_index','composite_index']
        yield fields
        for item in items:
            if not item.get('keyword') or 'points' in item:
                raise ValueError('Expected a related keyword')
            yield [item.get(k) for k in fields]
        return
    yield ['keyword','date','search_index','composite_index','day_change_pct']
    for item in items:
        if not isinstance(item.get('points'), list) or not item.get('keyword'):
            raise ValueError('Expected keyword and points')
        scores = {}
        for point in sorted(item['points'], key=lambda x:x['date']):
            day = date.fromisoformat(point['date'][:10])
            score = point.get('search_index')
            prev = scores.get(day - timedelta(days=1))
            change = round((score / prev - 1)*100, 2) if prev and score is not None else None
            scores[day] = score
            yield [item['keyword'], day.isoformat(), score, point.get('composite_index'), change]


def safe(value):
    if isinstance(value, str) and value.lstrip().startswith(('=', '+', '-', '@')):
        return "'" + value
    return value


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    source = ap.add_mutually_exclusive_group()
    source.add_argument('--input', type=Path)
    source.add_argument('--live', metavar='WORDS')
    ap.add_argument('--since')
    ap.add_argument('--until')
    ap.add_argument('--related', action='store_true')
    ap.add_argument('--max-price')
    args = ap.parse_args()
    try:
        if args.live is not None:
            if not args.until or not args.max_price or not (args.since or args.related):
                ap.error('Provide --until, --max-price and (for history) --since')
            op, params = request(args.live, args.since, args.until, args.related)
            from onefeedapi import OneFeedAPI, APIError
            try:
                body = OneFeedAPI().call(op, params, max_price=args.max_price, idempotency_key=str(uuid4()))
            except APIError as exc:
                ap.exit(1, f'HTTP {exc.status} · {exc.request_id} · billing {exc.billing}\n')
            print('Billing', (body.get('meta') or {}).get('billing'), file=sys.stderr)
        else:
            path = args.input or Path(__file__).with_name('sample.json')
            body = json.loads(path.read_text(encoding='utf-8'))
        table = list(rows(body, args.related))
        if len(table)==1:
            print('No results', file=sys.stderr)
        writer = csv.writer(sys.stdout)
        for row in table:
            writer.writerow(map(safe, row))
    except (ValueError, KeyError, TypeError, AttributeError, OSError) as exc:
        ap.error(str(exc))


if __name__ == '__main__':
    main()
