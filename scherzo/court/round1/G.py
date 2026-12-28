TITLE='Theme G'
IDEA='A confession made with the heart beating too fast to be careful.'
TIME='6/8'; KEY=r'b \major'; TEMPO=126; BEAT='4.'; BARS=23
R='R'
def heart(lo,hi):
    "one bar of heartbeat: low note, high answer, silence, twice"
    return r"%s8-. r8 r8 %s8-. r8 r8"%lo, r"r8 %s8-. r8 r8 %s8-. r8"%hi
H=[(("fs'","fs'"),("<ds'' b''>","<ds'' b''>")),   #1 B
   (("gs'","fs'"),("<cs'' b''>","<cs'' e''>")),   #2 C#m7, F#7
   (("fs'","fs'"),("<b' fs''>","<b' fs''>")),     #3 B/D#
   (("gs'","gs'"),("<b' e''>","<b' e''>")),       #4 E
   (("b'","gs'"),("<ds'' fs''>","<bs' fs''>")),   #5 B, G#7
   (("gs'","gs'"),("<cs'' gs''>","<cs'' gs''>")),   #6 C#m
   (("gs'","gs'"),("<b' ds''>","<b' ds''>")),     #7 G#m
   (("gs'","fs'"),("<b' e''>","<cs'' e''>")),     #8 C#m7, F#7
   (("fss'","fss'"),("<as' ds''>","<as' ds''>")), #9 D#7
   (("gs'","gs'"),("<b' ds''>","<ds'' gs''>")),   #10 G#m
   (("as'","gs'"),("<cs'' fs''>","<b' es''>")),    #11 F#, C#7
   (("fs'","fs'"),("<as' cs''>","<as' cs''>"))]   #12 F#
L=[heart(*x) for x in H]
P={
'fl1':[R,R,r"r4 b''8(\p as''4 fs''8)",R,R,R,R,R,r"r4 b''8(\p as''4 cs'''8)",R,R,R]+[R]*11,
'cl1':[R]*5+[r"r4 cs''8(\p ds''4 e''8)"]+[R]*5+[r"r4 cs''8(\p es''4 fs''8)"]+[R]*11,
'fg1':[R]*12+[r"b,2.\f",r"a4. gs4.",r"f2.\mp",r"g4.( fs4.)\>",r"fs2.~\p",r"fs2.\pp",R,R,R,R,R],
'hn1':[R]*12+[r"fs'8-.\mf fs'8-. r8 fs'8-. fs'8-. r8",r"e'8-. e'8-. r8 e'8-. e'8-. r8",r"c'2.\p",r"e'2.",r"d'2.\p",R,R,R,r"gs'2.\mf\<",r"ds'4. e'4.\f",r"ds'2."],
'hn2':[R]*12+[r"ds'8-.\mf ds'8-. r8 ds'8-. ds'8-. r8",r"cs'8-. cs'8-. r8 d'8-. d'8-. r8",r"a2.\p",r"c'4.( as4.)",r"b2.\p",R,R,R,r"b2.\mf\<",r"b4. as4.\f",r"b2."],
'timp':[R]*16+[R,r"fs,8-.\pp fs,8-. r8 fs,8-. fs,8-. r8",r"fs,8-. fs,8-. r8 fs,8-. fs,8-. r8",R,R,R,r"b,4.\mf r4."],
'vn1':[x[1] for x in L]+[r"ds'''2.\f",r"cs'''4.( fs''4 gs''8)",r"a''2.\mp",r"g''4.( fs''4.)",r"d''2.\p(",
  r"ds''2.\pp)",r"e''4.( b''4 as''8)",r"fs''2.\<",r"gs''2.\mf",r"fs''4.(\f cs'''4 as''8)",r"b''2."],
'vn2':[x[0] for x in L]+[r"<b' fs''>2.\f",r"<cs'' e''>4. <b' d''>4.",r"<a' c''>2.\mp",r"<g' c''>4.( <e' as'>4.)",r"<d' b'>2.\p",
  r"r8 <ds' b'>8-.\pp r8 r8 <ds' b'>8-. r8",r"r8 <e' b'>8-. r8 r8 <e' cs''>8-. r8",r"r8 <ds' b'>8-.\< r8 r8 <ds' b'>8-. r8",r"r8 <e' b'>8-.\mf r8 r8 <e' b'>8-. r8",r"r8 <ds' b'>8-. r8 r8 <e' cs''>8-. r8",r"<ds' b'>2."],
'vc':[r"ds'2.\mp",r"e'4.( b'4 as'8)",r"fs'2.",r"gs'2.",r"fs'4.( cs'4 ds'8)",r"e'2.",
  r"ds'2.",r"e'4.( b'4 as'8)",r"cs''2.\<",r"b'4.(\mf as'4 gs'8)",r"fs'4.( cs'4 es'8)",r"fs'2.\<",
  r"ds''2.\f",r"cs''4.( fs'4 gs'8)",r"a'2.\mp",r"g'4.( fs'4.)",r"d'2.\p(",
  r"ds'2.\pp)",r"e'4.( b'4 as'8)",r"fs'2.\<",r"gs'2.\mf",r"fs'4.(\f cs''4 as'8)",r"b'2."],
'va':[R]*12+[r"b'8-.\mf b'8-. r8 b'8-. b'8-. r8",r"a'8-. a'8-. r8 gs'8-. gs'8-. r8",r"<c' f'>2.\mp",r"<c' e'>4.( <as cs'>4.)",r"fs'2.\p",r"fs'8-.\pp r8 r8 fs'8-. r8 r8",r"gs'8-. r8 r8 fs'8-. r8 r8",r"fs'8-.\< r8 r8 fs'8-. r8 r8",r"gs'8-.\mf r8 r8 gs'8-. r8 r8",r"fs'8-. r8 r8 fs'8-. r8 r8",r"fs'2."],
'cbpz':[r"b4.\p r4.",r"cs'4. fs4.",r"ds'4. r4.",r"e'4. r4.",r"ds'4. bs4.",r"cs'4. r4.",
  r"gs4. r4.",r"e4. fs4.",r"fss4. r4.",r"gs4. r4.",r"cs'4. cs'4.",r"fs4. r4.",
  r"b4.\f b4.",r"a4. gs4.",r"f4.\mp r4.",r"g4. fs4.",r"fs4.\p r4.",r"fs4.\pp r4.",r"fs4. fs4.",r"a4.\< r4.",r"gs4.\mf e4.",r"fs4.\f fs4.",r"b4. r4."],
}
