import sqlite3
import unittest
from html.parser import HTMLParser
from cryptography.fernet import Fernet, InvalidToken


class Contracts(unittest.TestCase):
    def test_payment_ledger(self):
        with sqlite3.connect(':memory:') as db:
            db.executescript('CREATE TABLE payment(id TEXT PRIMARY KEY, amount INTEGER, refunded INTEGER CHECK(refunded>=0 AND refunded<=amount)); INSERT INTO payment VALUES("p",10000,0); CREATE TABLE receipt(id TEXT PRIMARY KEY, amount INTEGER);')
            def refund(event, amount):
                if type(amount) is not int or amount <= 0:
                    raise ValueError('invalid refund amount')
                with db:
                    old = db.execute('SELECT amount FROM receipt WHERE id=?', (event,)).fetchone()
                    if old:
                        if old[0] != amount:
                            raise ValueError('conflicting event')
                        return False
                    db.execute('INSERT INTO receipt VALUES(?,?)', (event, amount))
                    db.execute('UPDATE payment SET refunded=refunded+? WHERE id="p"', (amount,))
                    return True
            self.assertTrue(refund('r1', 4000))
            self.assertFalse(refund('r1', 4000))
            with self.assertRaises(ValueError):
                refund('r1', 5000)
            with self.assertRaises(sqlite3.IntegrityError):
                refund('r2', 7000)
            with self.assertRaises(ValueError):
                refund('r3', -1)
            self.assertEqual(db.execute('SELECT amount-refunded FROM payment').fetchone(), (6000,))
            self.assertEqual(db.execute('SELECT count(*) FROM receipt').fetchone(), (1,))

    def test_notification_consent(self):
        sent = set()
        def dispatch(key, consent):
            if not consent or key in sent:
                return 'suppressed'
            sent.add(key)
            return 'accepted_by_mock'
        self.assertEqual(dispatch('a', False), 'suppressed')
        self.assertEqual(dispatch('a', True), 'accepted_by_mock')
        self.assertEqual(dispatch('a', True), 'suppressed')

    def test_access_and_session(self):
        def allowed(session, owner, now):
            return bool(session and not session['revoked'] and now < session['expires'] and session['subject'] == owner)
        s = dict(subject='a', expires=10, revoked=False)
        self.assertTrue(allowed(s, 'a', 9))
        self.assertFalse(allowed(s, 'b', 9))
        self.assertFalse(allowed(s, 'a', 10))
        self.assertFalse(allowed(dict(s, revoked=True), 'a', 9))
        self.assertFalse(allowed(None, 'a', 9))

    def test_library_encryption(self):
        cipher = Fernet(Fernet.generate_key())
        token = cipher.encrypt(b'fixture only')
        self.assertEqual(cipher.decrypt(token), b'fixture only')
        with self.assertRaises(InvalidToken):
            cipher.decrypt(b'not a token')
        with self.assertRaises(InvalidToken):
            Fernet(Fernet.generate_key()).decrypt(token)

    def test_retention(self):
        def decision(requested, required_hold, expired):
            if required_hold:
                return 'restricted_hold'
            return 'delete' if requested or expired else 'retain'
        self.assertEqual(decision(True, True, False), 'restricted_hold')
        self.assertEqual(decision(True, False, False), 'delete')
        self.assertEqual(decision(False, False, True), 'delete')
        self.assertEqual(decision(False, False, False), 'retain')

    def test_collection_schema(self):
        class FixtureParser(HTMLParser):
            def __init__(self):
                super().__init__()
                self.ids = []
            def handle_starttag(self, tag, attrs):
                if tag == 'article':
                    self.ids.append(dict(attrs).get('data-record'))
        def parse(markup):
            p = FixtureParser()
            p.feed(markup)
            if not p.ids or None in p.ids or len(p.ids) != len(set(p.ids)):
                raise ValueError('fixture schema mismatch')
            return p.ids
        self.assertEqual(parse('<article data-record="a"></article>'), ['a'])
        for text in ('<article></article>', '<article data-record="a"></article>'*2):
            with self.assertRaises(ValueError):
                parse(text)

    def test_realtime_convergence(self):
        last = 4
        applied = []
        for seq in (4, 6, 5, 6, 6):
            if seq <= last:
                continue
            if seq != last + 1:
                self.assertEqual(seq, 6)
                continue
            applied.append(seq)
            last = seq
        self.assertEqual((last, applied), (6, [5, 6]))

    def test_inventory_and_url_mapping(self):
        declared = {'lib-a': '1', 'lib-b': '2'}
        actual = {'lib-a': '1', 'lib-b': '3'}
        self.assertEqual({name for name in actual if actual[name] != declared.get(name)}, {'lib-b'})
        redirects = {'/old': '/new'}
        canonical = {'/new': '/new'}
        self.assertTrue(all(canonical.get(target) == target for target in redirects.values()))
        self.assertFalse(canonical.get('/missing') == '/missing')


if __name__ == '__main__':
    unittest.main(verbosity=2)
