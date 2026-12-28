TITLE='Theme I'
IDEA='A driver sings at ease on a rattling cart, and the birds along the road copy the song.'
TIME='6/8'; KEY=r'g \major'; TEMPO=112; BEAT='4.'; BARS=24
R='R'
def j(a,b=None,m='',n=''):
    "the rattle: two quick strokes and a hole, twice"
    b=b or a
    return f"{a}8-.{m} {a}8-. r8 {b}8-.{n} {b}8-. r8"
def full(a,b,m=''):
    "the hole filled in"
    return f"{a}8-.{m} {a}8-. {a}8-. {b}8-. {b}8-. {b}8-."
P={
'picc':[R]*17+[r"r4. g''8-.\f a''8-. e''8-."]+[R]*6,
'fl1':[R,r"r4. d'''8-.\p e'''8-. b''8-.",R,r"r4. c'''8-. d'''8-. a''8-.",R,R,R,r"r4. a''8-. b''8-. fs''8-.",
       R,r"r4. d'''8-. e'''8-. b''8-.",R,r"r4. c'''8-. d'''8-. a''8-.",R,R,r"r4. a''8-.\< b''8-. fs''8-.",r"r4. r4 fs''8\!",
       r"g''4.\f~ g''4( a''8)",r"e''4.~ e''4( fs''8)",r"b''4.->~ b''4( a''8",r"g''4.\> e''4.)",r"r2.\!",R,r"r4. d'''8-.\p e'''8-. b''8-.",R],
'ob1':[R]*8+[r"d''4.\mp~ d''4( e''8)",r"b'4.~ b'4 r8",r"c''4.~ c''4( d''8)",r"a'4.~ a'4 r8",R,R,R,R,
       r"g''4.\f~ g''4( a''8)",r"e''4.~ e''4( fs''8)",r"b''4.->~ b''4( a''8",r"g''4.\> e''4.)",r"r2.\!",R,R,R],
'cl1':[R]*9+[r"r4. d''8-.\p e''8-. b'8-.",R,r"r4. c''8-. d''8-. a'8-.",R,R,r"r4. a'8-.\< b'8-. fs'8-.",r"r2.\!"]+[R]*8,
'fg1':[r"d2.\pp~",r"d2.",r"c2.~",r"c4.~ c4 r8"]+[R]*12+[r"b2.\mf",r"c'2.",r"b2.",r"c'4.\> cs'4.",r"r2.\!",R,R,R],
'fg2':[r"g,2.\pp~",r"g,2.~",r"g,2.~",r"g,4.~ g,4 r8"]+[R]*12+[r"e2.\mf",r"c2.",r"g2.",r"a4.\> a4.",r"r2.\!",R,R,R],
'hn1':[R]*12+[r"ef'2.\p",r"df'2.",r"d'2.\<",r"fs'2.",r"g'2.\!\mf",r"g'2.",r"g'2.",r"g'4.\> e'4 r8",r"r2.\!",R,R,R],
'hn2':[R]*12+[r"bf2.\p",r"af2.",r"a2.\<",r"c'2.",r"b2.\!\mf",r"c'2.",r"d'2.",r"c'4.\> cs'4 r8",r"r2.\!",R,R,R],
'tri':[R]*18+[r"c'4.\mf r4."]+[R]*5,
'vn1':[R]*8+[r"d''4.\mp~ d''4( e''8)",r"b'4.~ b'4 r8",r"c''4.~ c''4( d''8)",r"a'4.~ a'4 r8",
       r"bf'4\p( c''8 g'4.)",r"af'4( bf'8 f'4.)",r"a'4\<( b'8 fs'4.)",r"a'4( c''8 d''4 fs''8)",
       r"g''4.\f~ g''4( a''8)",r"e''4.~ e''4( fs''8)",r"b''4.->~ b''4( a''8",r"g''4.\> e''4.)",r"r2.\!",R,R,R],
'vn2':[R]*8+[j("<b g'>",m=r'\pp'),'%',j("<a f'>"),'%',j("<bf g'>"),j("<af f'>"),j("<a fs'>",m=r'\<'),full("<a fs'>","<a fs'>"),
       j("<b g'>",m=r'\mf'),j("<c' g'>"),j("<b g'>"),j("<c' g'>","<cs' a'>",m=r'\>'),r"r2.\!",R,R,R],
'va':[j("<g d'>",m=r'\pp'),'%',j("<f c'>"),'%',j("<g d'>"),j("<a d'>"),j("<g e'>"),j("<c' e'>","<c' fs'>"),
      j("<g d'>"),j("<g d'>"),j("<f c'>"),'%',j("<ef bf>"),j("<df af>"),j("<d a>",m=r'\<'),full("<d a>","<fs c'>"),
      j("<g e'>",m=r'\mf'),'%',j("<g d'>"),j("<a e'>","<g e'>",m=r'\>'),j("<g b>",m=r'\pp'),j("<g b>","<fs c'>"),j("<g d'>"),r"<g b>8-. r8 r8 r4."],
'vc':[r"d'4.\mp~ d'4( e'8)",r"b4.~ b4 r8",r"c'4.~ c'4( d'8)",r"a4.~ a4 r8",r"b4( c'8 d'4 e'8)",r"f'4.->~ f'4( e'8)",r"d'4.~ d'4( b8)",r"a4.~ a4 r8",
      r"<g, d>2.\pp~",r"<g, d>2.",r"<g, c>2.~",r"<g, c>2.",r"<ef, bf,>2.",r"<df, af,>2.",r"<d, a,>2.\<",r"<d, a,>4\! r8 r4.",
      r"g'4.\f~ g'4( a'8)",r"e'4.~ e'4( fs'8)",r"b'4.->~ b'4( a'8",r"g'4.\> e'4.)",r"d'4.\p~ d'4( e'8)",r"b4.( a4.)",r"g2.~\>",r"g8\! r8 r8 r4."],
'cbpz':[r"g4.\p r4.",r"g4. r4.",r"g4. r4.",r"g4. r4.",r"g4. r4.",r"d4. r4.",r"e4. r4.",r"a4. d4.",
        r"g4. r4.",r"g4. r4.",r"g4. r4.",r"g4. r4.",r"ef4. r4.",r"df4. r4.",r"d4. r4.",r"d4. d4.",
        r"e4.\mf r4.",r"c4. r4.",r"g4. r4.",r"a4. a4.",r"d4.\p r4.",r"d4. d4.",r"g4. r4.",r"g8 r8 r8 r4."],
}
