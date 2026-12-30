#!/usr/bin/env python3
"""Check map drafts and map text for items that don't exist in this hack.

Items come from constants/item_constants.asm (const, add_tm -> TM_*, add_hm -> HM_*).
Removed items are every item constant the file's git history ever added that is
gone now (EVERSTONE, X_SPECIAL, TM_ROCK_SMASH, ...).

  .amap drafts   `obj item` / `obj hidden`: the label's trailing CamelCase words name the
                 item (Route32GreatBall -> GREAT_BALL), or a trailing comment does
                 (`obj item 4 6 Label  # MIST_STONE`). A removed item is an error; a label
                 naming no item (shore_item) is a placeholder, listed with --strict.
  .amap comments, map text (text/line/cont/para/next), and any .md passed in:
                 an all-caps removed item name (EVERSTONE) is reported.

Usage: item_lint.py [PATH...]   (default: maps docs/mapgen; .md and .txt only when passed)
"""

import argparse
import difflib
import os
import re
import subprocess
import sys

REPO = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True,
	text=True, check=True).stdout.strip()
CONSTS = 'constants/item_constants.asm'
NOT_ITEMS = re.compile(r'^(_|HELD_|ITEMATTR_|ITEM_[0-9A-F]{2}$|MART|PARTYMENU|[TH]M_\d+$|NUM_|NO_ITEM$)')


def item_names(lines):
	out = []
	for line in lines:
		m = re.match(r'\+?\s*const\s+(\w+)', line)
		if m:
			out.append(m.group(1))
			continue
		m = re.match(r'\+?\s*add_(tm|hm)\s+(\w+)', line)
		if m:
			out.append(f'{m.group(1).upper()}_{m.group(2)}')
	return [n for n in out if not NOT_ITEMS.match(n)]


def load_items():
	current = set(item_names(open(os.path.join(REPO, CONSTS))))
	log = subprocess.run(['git', 'log', '-p', '--format=', '--', CONSTS], cwd=REPO,
		capture_output=True, text=True).stdout
	added = [l for l in log.splitlines() if l.startswith('+')]
	removed = set(item_names(added)) - current
	shown = set()
	for line in open(os.path.join(REPO, 'data/items/names.asm')):
		m = re.match(r'\s*li\s+"([^"]*)"', line)
		if m:
			shown.add(m.group(1).strip())
	# a removed constant whose display name lives on (BLACKBELT -> BLACKBELT_I), or was
	# renamed to end a longer one (PASS -> RAIL PASS), is fine in text
	gone_text = {n.replace('_', ' '): n for n in removed
		if not n.startswith(('TM_', 'HM_'))
		and not any(f' {s}'.endswith(' ' + n.replace('_', ' ')) for s in shown)}
	return current, removed, gone_text


def tails(label):
	"""UPPER_SNAKE forms of every suffix starting at a capital, longest first:
	UnionCave1FXAttack -> ..., X_ATTACK, ATTACK."""
	out = []
	for i, c in enumerate(label):
		if c.isupper():
			t = re.sub(r'([a-z0-9])([A-Z])', r'\1_\2', label[i:])
			out.append(re.sub(r'([A-Z]+)([A-Z][a-z])', r'\1_\2', t).upper())
	return out


def resolve(label, names):
	return next((t for t in tails(label) if t in names), None)


def suggest(name, current):
	return difflib.get_close_matches(name, sorted(current), n=2, cutoff=0.6)


class Lint:
	def __init__(self):
		self.current, self.removed, self.gone_text = load_items()
		words = sorted(self.gone_text, key=len, reverse=True)
		self.text_re = re.compile(r'(?<![A-Z0-9_])(' + '|'.join(map(re.escape, words)) + r')(?![A-Z0-9_])') if words else None
		self.errors = 0
		self.unnamed = []  # placeholder labels that name no item

	def report(self, path, n, msg):
		rel = os.path.relpath(path, REPO) if path.startswith(REPO + os.sep) else path
		print(f'{rel}:{n}: {msg}')
		self.errors += 1

	def text(self, path, n, s):
		if self.text_re:
			for m in self.text_re.finditer(s):
				self.report(path, n, f'{m.group(1)} was removed from this hack')

	def amap(self, path):
		for n, raw in enumerate(open(path), 1):
			line, _, comment = raw.rstrip('\n').partition('#')
			w = line.split()
			if len(w) >= 5 and w[0] == 'obj' and w[1] in ('item', 'hidden'):
				label, explicit = w[4], comment.split()[0] if comment.split() else ''
				if explicit and re.fullmatch(r'[A-Z][A-Z0-9_]*', explicit):
					if explicit not in self.current:
						why = 'was removed' if explicit in self.removed else "isn't an item"
						self.report(path, n, f'{explicit} {why}; maybe {suggest(explicit, self.current)}')
					continue
				if resolve(label, self.current):
					continue
				gone = resolve(label, self.removed)
				if gone:
					self.report(path, n, f'{label}: {gone} was removed; maybe {suggest(gone, self.current)}')
				else:
					self.unnamed.append((path, n, label))
			elif comment:
				self.text(path, n, comment)

	def asm(self, path):
		for n, line in enumerate(open(path, encoding='utf-8', errors='replace'), 1):
			m = re.match(r'\s*(text|line|cont|para|next)\s+"([^"]*)"', line)
			if m:
				self.text(path, n, m.group(2))

	def md(self, path):
		for n, line in enumerate(open(path, encoding='utf-8', errors='replace'), 1):
			self.text(path, n, line)


def files(paths):
	for p in paths:
		p = os.path.join(REPO, p) if not os.path.isabs(p) else p
		if os.path.isfile(p):
			yield p, True
			continue
		for d, _, fs in os.walk(p):
			for f in sorted(fs):
				yield os.path.join(d, f), False


def main():
	ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
	ap.add_argument('paths', nargs='*', default=['maps', 'docs/mapgen'])
	ap.add_argument('--strict', action='store_true',
		help='also fail on item objects whose label names no item (placeholders)')
	args = ap.parse_args()
	lint = Lint()
	for path, explicit in files(args.paths):
		if path.endswith('.amap') or (explicit and path.endswith('.txt')):
			lint.amap(path)  # .txt: the _objs/_header pieces builders splice into an .amap
		elif path.endswith('.asm'):
			lint.asm(path)
		elif path.endswith('.md') and explicit:
			lint.md(path)
	if lint.unnamed:
		if args.strict:
			for path, n, label in lint.unnamed:
				lint.report(path, n, f'{label} names no item; add "# CONST" after the obj line')
		else:
			print(f'note: {len(lint.unnamed)} item objects are placeholders that name no item (--strict lists them)',
				file=sys.stderr)
	if lint.errors:
		print(f'{lint.errors} problem(s)', file=sys.stderr)
	sys.exit(1 if lint.errors else 0)


if __name__ == '__main__':
	main()
