TITLE='Theme D'
IDEA='Far off in the dark someone sings to themselves, and does not know that everything which was running has stopped to hear.'
TIME='6/8'; KEY=r'g \major'; TEMPO=132; BEAT='4.'; BARS=20
S='R'
tune=[r"b'2.\p~", r"b'4.~ b'8 c''8( b'8", r"fs'2.)", r"g'4.( a'4.)", r"d''2.~", r"d''4.~ d''8 e''8( d''8", r"a'2.)~", r"a'4 r8 b'4.(",
 r"e''4.\< d''4.\!)", r"b'4.(\> g'4.", r"a'2.", r"fs'4.)\! r4."]
tune2=[r"b'2.\p~", r"b'4.\<~ b'8 c''8( b'8", r"f''2.\mf)~", r"f''4.\>~ f''8 ef''8( d''8", r"b'4.\p)~ b'8 c''8( b'8", r"fs'2.\>", r"g'2.\pp)~", r"g'4. r4."]
fl=[r"r4. b''8-.\ppp d'''8-. b''8-.", r"r4. b''8-. d'''8-. b''8-.", r"r4. b''8-. a''8-. fs''8-.", r"r4. g''8-. a''8-. b''8-.",
 r"r4. d'''8-. b''8-. g''8-.", '%', r"r4. c'''8-. e'''8-. c'''8-.", r"r4. b''8-. a''8-. g''8-.",
 r"r4. e'''8-. c'''8-. g''8-.", r"r4. d'''8-. b''8-. g''8-.", r"r4. c'''8-. a''8-. e''8-.", r"r4. d'''8-. c'''8-. a''8-."]
P={
'fl1':fl+[fl[1],fl[1],S,S,S,S, r"r4. b''8-.\ppp d'''8-. b''8-.", r"r4. g'''8-. r4"],
'cl1':tune+tune2,
'fg1':[S]*14+[r"df'2.\mp~", r"df'4.\> c'4.\!", S,S,S,S],
'fg2':[S]*14+[r"af2.\mp~", r"af4.\>~ af4.\!", S,S,S,S],
'hn1':[S]*14+[r"af'2.\mp~", r"af'4.\>~ af'4.\!", S,S, r"r4. ef'4\pp( d'8~", r"d'4.) r4."],
'hn2':[S]*14+[r"f'2.\mp~", r"f'4.\>~ f'4.\!", S,S,S,S],
'hn3':[r"d'2.\pp~"]+[r"d'2.~"]*6+[r"d'4. r4."]+[S]*4+[r"d'2.\pp~", r"d'4. r4.", r"df'2.\mp~", r"df'4.\> d'4.\!", S,S,S,S],
'hn4':[r"g2.\pp~"]+[r"g2.~"]*6+[r"g4. r4."]+[S]*4+[r"g2.\pp~", r"g4. r4.", r"af2.\mp~", r"af4.\>~ af4.\!", S,S, r"g2.\pp~", r"g4. r4."],
'vn1':[r"d'''8-.\ppp^\markup{con sord.} e'''8-. d'''8-. r4.", r"d'''8-. e'''8-. d'''8-. r4.", r"d'''8-. e'''8-. d'''8-. r4.", r"e'''8-. d'''8-. b''8-. r4.", r"b''8-. d'''8-. e'''8-. r4.", '%', r"e'''8-. fs'''8-. e'''8-. r4.", r"e'''8-. d'''8-. c'''8-. r4.",
  r"g''8-. c'''8-. e'''8-. r4.", r"g''8-. b''8-. d'''8-. r4.", r"e''8-. a''8-. c'''8-. r4.", r"fs''8-. a''8-. c'''8-. r4.", r"d'''8-. e'''8-. d'''8-. r4.", '%', S,S,S,S, r"d'''8-.\ppp e'''8-. d'''8-. r4.", r"d'''8-. e'''8-. d'''8-. r4."],
'vn2':[S]*8+[r"<e' g'>2.\pp^\markup{con sord.}", r"<d' g'>2.", r"<c' e'>2.", r"<a c'>4. r4.", S,S,S,S, r"<d' g'>2.\pp", r"<a c'>2.", r"<g b>2.~", r"<g b>4. r4."],
'va':[r"b'2.\p^\markup{con sord., espr.}~"]+tune[1:]+tune2,
'vc':[S]*12+[r"b'2.\p^\markup{espr.}~"]+tune2[1:],
'vcpz':[r"g,4.\p^\markup{con sord.} r4.", S, r"g,4. r4.", S, r"g,4. r4.", S, r"g,4. r4.", S, r"c4. g4.", r"b,4. g4.", r"a,4. e4.", r"d4. r4."]+[S]*8,
'cb':[S]*14+[r"df2.\mp~", r"df4.\> d4.\!", r"d2.\pp~", r"d4.~ d4 r8", S,S],
'cbpz':[r"g,4.\p r4.", S,S,S, r"g,4. r4.", S,S,S, r"c4. r4.", r"b,4. r4.", r"a,4. r4.", r"d4. r4.", r"g,4. r4.", S,S,S,S,S, r"g,4.\p r4.", S],
}
