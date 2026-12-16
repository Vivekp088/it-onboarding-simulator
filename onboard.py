"""Track simulated readiness decisions. No real accounts or devices are changed."""
import argparse
import csv
import re
import sys
import json
import sqlite3

CHECKS = ('approval', 'account', 'device', 'mfa', 'access', 'orientation')


def open_db(path):
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    db.execute('PRAGMA foreign_keys=ON')
    db.executescript("""
    CREATE TABLE IF NOT EXISTS requests(
      ticket TEXT PRIMARY KEY, owner TEXT NOT NULL, recipient TEXT);
    CREATE TABLE IF NOT EXISTS history(
      seq INTEGER PRIMARY KEY, ticket TEXT REFERENCES requests(ticket),
      item TEXT, outcome TEXT, actor TEXT, note TEXT,
      recorded TEXT DEFAULT CURRENT_TIMESTAMP);
    """)
    return db


def clean(value):
    if not value.strip():
        raise ValueError('Missing required field')
    return value.strip()


def status(db, ticket):
    ticket = clean(ticket)
    row = db.execute('SELECT * FROM requests WHERE ticket=?', (ticket,)).fetchone()
    if not row:
        raise ValueError('Unknown ticket')
    events = [dict(e) for e in db.execute('SELECT * FROM history WHERE ticket=? ORDER BY seq', (ticket,))]
    checks = dict.fromkeys(CHECKS, 'pending')
    for event in events:
        if event['item'] in checks:
            checks[event['item']] = event['outcome']
    return dict(row) | {'checks': checks, 'blockers': [k for k,v in checks.items() if v != 'pass'],
                        'events': events}


def create(db, ticket, owner):
    ticket, owner = clean(ticket), clean(owner)
    with db:
        db.execute('INSERT INTO requests(ticket,owner) VALUES (?,?)', (ticket, owner))
        db.execute("INSERT INTO history(ticket,item,outcome,actor,note) VALUES (?,'request','open',?,'Intake')",
                   (ticket, owner))


def record(db, ticket, item, outcome, actor, note):
    ticket, actor, note = clean(ticket), clean(actor), clean(note)
    with db:
        db.execute('BEGIN IMMEDIATE')
        current = status(db, ticket)
        if current['recipient']:
            raise ValueError('Handoff already complete')
        if item == 'handoff':
            outcome = clean(outcome)
            if current['blockers']:
                raise ValueError('Unresolved checks: ' + ', '.join(current['blockers']))
            db.execute('UPDATE requests SET recipient=? WHERE ticket=?', (outcome, ticket))
        elif item not in CHECKS or outcome not in ('pass','fail'):
            raise ValueError('Unknown check or result')
        db.execute('INSERT INTO history(ticket,item,outcome,actor,note) VALUES (?,?,?,?,?)',
                   (ticket, item, outcome, actor, note))


def export_staff(db, ticket, staff_id, role, stream):
    """Send only a fictional ID and role to the browser Shift Desk importer."""
    snapshot = status(db, ticket)
    if not snapshot["recipient"] or snapshot["blockers"]:
        raise ValueError("Complete handoff before export")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.:-]{0,63}", staff_id):
        raise ValueError("Invalid staff ID")
    if role not in ("support", "operations", "analyst"):
        raise ValueError("Unknown role")
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerows([["id", "role"], [staff_id, role]])


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--db', default='tickets.sqlite')
    cmds = cli.add_subparsers(dest='cmd', required=True)
    for command, fields in [('new','ticket owner'), ('check','ticket item result actor note'),
                            ('handoff','ticket recipient actor note'), ('show','ticket'),
                            ('export','ticket staff_id role')]:
        parser = cmds.add_parser(command)
        for field in fields.split():
            parser.add_argument(field, choices=CHECKS if field=='item' else None)
    args = cli.parse_args()
    db = open_db(args.db)
    try:
        if args.cmd == 'new':
            create(db, args.ticket, args.owner)
        elif args.cmd == 'check':
            record(db, args.ticket, args.item, args.result, args.actor, args.note)
        elif args.cmd == 'handoff':
            record(db, args.ticket, 'handoff', args.recipient, args.actor, args.note)
        if args.cmd == 'export':
            export_staff(db, args.ticket, args.staff_id, args.role, sys.stdout)
        else:
            print(json.dumps(status(db, args.ticket), indent=2))
    except (ValueError, sqlite3.Error) as error:
        cli.error(str(error))
    finally:
        db.close()
