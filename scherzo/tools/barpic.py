#!/usr/bin/env python3
"""One bar of one part, engraved as a small picture, for the "Before and after" tables of the pages.
pic(lily, work, piecefile, part, text) -> (png bytes, width px, height px).  The text is the bar as it stands in the piece file;
clef, key and time are those the full score gives that part (score.engrave). Sounding pitch, basses an octave above their sound,
as in the full score. A tie or a hairpin that runs on into the next bar is drawn to the barline. Kept in the work folder under the hash of what was engraved, so a second build is quick."""
import os,re,subprocess,hashlib,struct,sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); import score
_M={}
def pic(lily,work,piece,part,text):
    M=_M.get(piece) or _M.setdefault(piece,score.load(piece)); q=M.LEN/4
    clef='bass' if re.match('fg|tb|tu|timp|vc|cb',part) else 'alto' if part[:2]=='va' else 'treble'
    body=f'R1*{q.numerator}/{q.denominator}' if text.strip()=='R' else text
    if re.search(r'~\s*$',body): body=re.sub(r'~\s*$',r'\\laissezVibrer',body)                      # a tie into the next bar: shown as a tie leading out
    plain=re.sub(r'\\markup\s*\{[^}]*\}','',body); end=')' if plain.count('(')>plain.count(')') else ''                # a slur that runs on: drawn to the barline
    hp=[m.end() for m in re.finditer(r'\\[<>]',body)]
    if hp and not re.search(r'\\(!|[pmfs]+z?)(?![a-zA-Z])',body[hp[-1]:]): body+=' <>\\!'+end; end=''           # a hairpin that runs on past the bar: drawn to the barline
    if end: body+=' <>'+end
    ly=('\\version "2.26.0"\n\\language "english"\n\\header { tagline=##f }\n\\paper { indent=0 ragged-right=##t }\n'
        f'\\score {{ \\new Staff {{ \\clef {clef} \\key {M.KEY} \\time {M.TIME} {body} \\bar "|" }}\n'
        '\\layout { \\context { \\Score \\omit BarNumber } } }\n')
    h=hashlib.md5(ly.encode()).hexdigest()[:12]; base=f'{work}/bar-{h}'; png=base+'.cropped.png'
    if not os.path.exists(png):
        open(base+'.ly','w').write(ly)
        r=subprocess.run([lily,'--png','-dresolution=220','-dcrop','-o',base,base+'.ly'],capture_output=True,text=True)
        if r.returncode or not os.path.exists(png): raise SystemExit(f'bar picture: {piece} {part}: {r.stderr[-600:]}')
    d=open(png,'rb').read(); w,hh=struct.unpack('>II',d[16:24]); return d,w,hh
if __name__=='__main__':
    d,w,h=pic(sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4],sys.argv[5]); print(len(d),w,h)
