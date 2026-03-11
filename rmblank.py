#!/usr/bin/env python3
"""rmblank - Remove blank lines. Zero deps."""
import sys
def main():
    squeeze='--squeeze' in sys.argv or '-s' in sys.argv
    files=[a for a in sys.argv[1:] if not a.startswith('-')]
    src=open(files[0]) if files else sys.stdin
    prev_blank=False
    for line in src:
        blank=not line.strip()
        if blank and not squeeze:continue
        if blank and squeeze:
            if prev_blank:continue
            prev_blank=True
        else:prev_blank=False
        print(line,end='')
if __name__=='__main__':main()
