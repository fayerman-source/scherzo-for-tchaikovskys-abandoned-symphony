"""Builds section7/N8.py from section6/N7.py: every change is one line below (part, bar, old, new).
Run from scherzo/:  python3 section7/build-N8.py     It refuses to write if any old bar is not what is stated here."""
import re
SRC='section6/N7.py'; DST='section7/N8.py'
COMMA=r"^\markup { \fontsize #5 \char ##x002C }"   # a comma: the breath
C=[]
# 1. bar 171: cellos out of the plucked E-flat (they bow at 172)
C.append(('vcpz',171,r"g8 r4 ef8 r4",r"g8 r4 r4."))
# 2. bar 171: horn 4 on G3, not B-flat3
C.append(('hn4',171,r"r4. bf8->\f r4",r"r4. g8->\f r4"))
# 3. bar 169: D for the seventh C
C.append(('ob2',169,r"r4. c''8->\f r4",r"r4. d''8->\f r4"))
# second violins: A, not D. D there makes octaves with the bass across the rest (G over G in 168, D over D in 169): section7/across-rests.py
C.append(('vn2',169,r"r4. <c'' fs''>8->\f r4",r"r4. <a' fs''>8->\f r4"))
# 4. bars 208-211: strike, fall to mf, strike ff again at 210 with trumpet 1 on D5
for p,n in [('fg1',"g,"),('fg2',"g,"),('hn1',"g'"),('hn2',"d'"),('hn3',"b"),('hn4',"g"),('tp1',"g'"),('tp2',"g'"),
            ('tb1',"b"),('tb2',"g"),('tb3',"g,"),('tu',"g,,")]:
    C.append((p,208,rf"{n}2.\ff~",rf"{n}2.\ff\>~"))
    C.append((p,209,rf"{n}4.~ {n}4 r8",rf"{n}4.\mf~ {n}4 r8"))
    if p!='tp1': C.append((p,210,rf"{n}2.->~",rf"{n}2.->\ff~"))
C.append(('tp1',210,r"g'2.->~",r"d''2.->\ff~"))
C.append(('tp1',211,r"g'4.~ g'4 r8",r"d''4.~ d''4 r8"))
for p in ('vc','cb'):
    C.append((p,208,r"g,2.\ff~",r"g,2.\ff\>~")); C.append((p,209,r"g,2.",r"g,2.\mf")); C.append((p,210,r"g,2.->~",r"g,2.->\ff~"))
C.append(('timp',208,r"g,2.\ff~^\markup { tr }",r"g,2.\ff\>~^\markup { tr }"))
C.append(('timp',209,r"g,2.~^\markup { tr }",r"g,2.\mf\<~^\markup { tr }"))
C.append(('timp',210,r"g,2.~^\markup { tr }",r"g,2.\ff~^\markup { tr }"))
# one-liners
C.append(('timp',162,r"R",r"r2.^\markup { \italic { muta As in G } }"))
C.append(('timp',172,r"R",r"r2.^\markup { \italic { muta Es in E } }"))
C.append(('fl1',171,r"cs'''8( d'''8-.) g''8-. g'''8-. r4",r"cs'''8( d'''8-.) g''8-. g'''8-. r4"+COMMA))
C.append(('vn1',171,r"cs'''8( d'''8-.) g''8-. g'''8-. r4",r"cs'''8( d'''8-.) g''8-. g'''8-. r4"+COMMA))
C.append(('fg1',170,r"g8-.\f r4 r4.",r"g2.\f"))
C.append(('fg2',170,r"g,8-.\f r4 r4.",r"g,2.\f"))

t=open(SRC).read()
for p,bar,old,new in C:
    m=re.search(r"^'"+p+r"':\[",t,re.M); assert m,p
    it=re.compile(r"""r"([^"]*)"|r'([^']*)'"""); pos=m.end(); k=0   # both kinds of literal, so the count holds after an edit
    for x in it.finditer(t,pos):
        k+=1
        if k==bar: break
    assert (x.group(1) if x.group(1) is not None else x.group(2))==old,(p,bar,x.group(0),old)
    assert '"' not in new
    lit='r"'+new+'"'
    t=t[:x.start()]+lit+t[x.end():]
t=t.replace("TITLE='Scherzo: the whole, bars 1 to 217","TITLE='Scherzo (N8): the whole, bars 1 to 217",1)
open(DST,'w').write(t)
print(len(C),'part-bars changed'); [print(f'{p} {b}') for p,b,_,_ in C]
