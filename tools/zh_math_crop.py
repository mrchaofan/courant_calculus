"""Recover locally isolated mathematical expressions from verified source bands."""

import hashlib
import re
import numpy as np

from source_paths import SOURCES


def gaps(mask, lo, hi, minimum=4):
    """Return gap centres in the closed pixel interval [lo, hi]."""
    lo, hi = max(0, int(lo)), min(len(mask), int(hi)+1)
    if hi <= lo:
        return []
    changes = np.flatnonzero(np.diff(np.r_[False, ~mask[lo:hi], False])).reshape(-1, 2)
    return [int(lo+(a+b)//2) for a,b in changes if b-a >= minimum]


def row_slice(page, line, band, group):
    """Find blank rows over the expression plus a few adjoining characters."""
    x,y,r,b=band
    size=max(7,line[2])
    pad=.9*size
    left=max(x,round((group[0][1]-page.ox-pad)*page.sx))
    right=min(r,round((group[-1][2]-page.ox+pad)*page.sx))
    if left>=right:
        return None
    occupied=page.ink[y:b,left:right].any(axis=1)
    # A single record may include a very tall mathematical glyph quite far
    # from this group. Try a baseline estimate as well as the record's bounds.
    baseline=round((line[0]-page.oy)*page.sy)-y
    top=round((line[1][1]-page.oy)*page.sy)-y
    bottom=round((line[1][3]-page.oy)*page.sy)-y
    top=min(max(top,baseline-1.15*size*page.sy),baseline-.82*size*page.sy)
    bottom=max(min(bottom,baseline+.50*size*page.sy),baseline+.24*size*page.sy)
    top_gaps=gaps(occupied,top-5.5*page.sy,baseline-.50*size*page.sy)
    bottom_gaps=gaps(occupied,baseline+.10*size*page.sy,bottom+5.0*page.sy)
    # The bounding box of the full recorded source band is already verified
    # to enclose all original ink. Its outer edge can precede the OCR box.
    if 0 <= baseline < 2.1*size*page.sy and not occupied[0]:
        top_gaps.append(0)
    if 0 <= len(occupied)-baseline < 1.1*size*page.sy and not occupied[-1]:
        bottom_gaps.append(len(occupied))
    if not top_gaps or not bottom_gaps:
        return None
    first=min(top_gaps,key=lambda yy:abs(yy-top))
    last=min(bottom_gaps,key=lambda yy:abs(yy-bottom-.65*page.sy))
    if first>=last:
        return None
    return first+y,last+y


def adjacent_cut(page, cols, left, right, band_left):
    end=(left[2]-page.ox)*page.sx-band_left
    start=(right[1]-page.ox)*page.sx-band_left
    if end-start > 1.8*page.sx:
        return None
    choices=gaps(cols,end-1.35*page.sx,start+1.35*page.sx)
    if not choices:
        return None
    return band_left + min(choices,key=lambda xx:abs(xx-(end+start)/2))


def source_file(page, name, box):
    folder=SOURCES / "zh/notation" / page.key
    folder.mkdir(parents=True,exist_ok=True)
    target=folder/name
    if not target.exists():
        page.img.crop(box).save(target)
    return f"../notation/{page.key}/{name}"


def short_hash(box):
    return hashlib.blake2s(",".join(str(i) for i in box).encode("ascii"),digest_size=7).hexdigest()


def context_link(page, line, group, band, link):
    # Position the reader on the expression in the COMPLETE original plate.
    # Coordinates guide the viewport; they never truncate the source bitmap.
    x,y,r,b=band
    size=max(7,line[2])
    a=max(x,min(r,(group[0][1]-page.ox)*page.sx))
    d=max(a,min(r,(group[-1][2]-page.ox)*page.sx))
    c=max(y,min(b,(line[0]-page.oy-size*.85)*page.sy))
    f=max(c,min(b,(line[0]-page.oy+size*.35)*page.sy))
    location=",".join(f"{v:.5f}" for v in ((a-x)/(r-x),(c-y)/(b-y),(d-x)/(r-x),(f-y)/(b-y)))
    return f'<a class="formula-context" data-focus="{location}" href="{link}" aria-label="在原书图中定位此式">见原式</a>'


def safe_math_markup(page,line,words,group,band,link):
    """Return an exact source-image tag or a link to an intact source context.

    All cuts lie in white space. The crop always comes from the original
    resolution bitmap. OCR helps find boundaries but never supplies glyphs.
    """
    def fallback():
        return context_link(page,line,group,band,link)

    if page.n in (234,260,603,604,605):
        return None
    # A trailing binary operator usually means OCR put the remainder in a
    # separate record. Point into the intact expression in that case.
    if re.search(r"[+=<>≤≥×÷±−]$", group[-1][0]):
        return fallback()
    x,y,r,b=band
    area=row_slice(page,line,band,group)
    baseline,size=line[0],max(7.0,line[2])
    if not area:
        return fallback()
    top,bottom=area
    height=(bottom-top)/page.sy
    y_mid=(((top+bottom)/2)/page.sy)+page.oy
    if not (.53*size<=height<=2.45*size and abs(y_mid-(baseline-size*.25))<size*.63):
        return fallback()
    cols=page.ink[top:bottom,x:r].any(axis=0)
    i=next((j for j,w in enumerate(words) if w is group[0]),None)
    if i is None:
        return fallback()
    j=i+len(group)
    left=adjacent_cut(page,cols,words[i-1],words[i],x) if i else x
    right=adjacent_cut(page,cols,words[j-1],words[j],x) if j<len(words) else r
    expected0=(group[0][1]-page.ox)*page.sx
    expected1=(group[-1][2]-page.ox)*page.sx
    # Detached numerator/denominator/limit records outside the putative
    # line must remain together. Separate ordinary lines with prose are
    # legitimate neighbours; compact mathematical records require caution.
    nearby=False
    for o in page.lines:
        if o is line or abs(o[0]-baseline)<.8 or abs(o[0]-baseline)>2*size:
            continue
        a,c=o[1][0],o[1][2]
        if a>=group[-1][2]+1 or c<=group[0][1]-1:
            continue
        if len(o[4])>4 or sum(w[3] and len(w[0])>=3 for w in o[4])>=2:
            continue
        if top <= (o[0]-page.oy)*page.sy <= bottom:
            continue
        nearby=True
        break
    if left is None or right is None or right<=left or nearby:
        return fallback()

    region=page.ink[top:bottom,left:right]
    xs=np.flatnonzero(region.any(axis=0))
    ys=np.flatnonzero(region.any(axis=1))
    if not len(xs) or not len(ys):
        return fallback()
    first,last=left+int(xs[0]), left+int(xs[-1])+1
    # Include all ink between the adjacent English words. Large differences
    # from the group's expected extent may indicate another line or panel.
    if max(abs(first-expected0),abs(last-expected1))>max(3.2*page.sx,.10*(expected1-expected0)):
        return fallback()
    # Reject short outlying rows immediately above/below a white cut. They
    # might be unrecognized detached superscripts or bounds of this group.
    for qa,qb in [(max(y,top-round(.48*size*page.sy)),top),
                  (bottom,min(b,bottom+round(.48*size*page.sy)))]:
        if qb<=qa:
            continue
        pixels=page.ink[qa:qb,x:r].any(axis=0)
        if pixels.sum()<page.sx*26 and pixels[max(0,first-x-3):last-x+3].any():
            return fallback()
    box=(max(left,first-2),max(top,top+int(ys[0])-2),
         min(right,last+2),min(bottom,top+int(ys[-1])+3))
    a,c,d,f=box
    if (d-a)/page.sx>size*16 or (f-c)/page.sy>size*1.95:
        return fallback()
    piece=page.ink[c:f,a:d]
    if piece[0].any() or piece[-1].any() or piece[:,0].any() or piece[:,-1].any():
        return fallback()
    url=source_file(page,"expr-"+short_hash(box)+".png",box)
    width=(d-a)/page.sx/size
    offset=((baseline-page.oy)*page.sy-f)/page.sy/size
    return (f'<img class="inline-scan" src="{url}" alt="原书行内公式" '
            f'width="{d-a}" height="{f-c}" style="width:{width:.3f}em;height:auto;vertical-align:{offset:.3f}em">')
