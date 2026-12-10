"""Build the reusable character plates. Requires Pillow and a bold TrueType font."""
import argparse
from itertools import groupby
from pathlib import Path
from html import escape
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "assets/art"
NAVY = "#09111f"


def svg(width, height, name, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            f'role="img"><title>{escape(name)}</title>{body}</svg>\n')


def glyph_rows(rows, width, height, color, font_size):
    # Explicit row widths keep the cell geometry stable across host fonts.
    line_height = height / len(rows)
    output = []
    for i, row in enumerate(rows):
        start = len(row) - len(row.lstrip())
        visible = row.strip()
        if visible:
            cell = width / len(row)
            output.append(f'<text x="{start*cell:.2f}" y="{(i+.85)*line_height:.2f}" '
                          f'textLength="{len(visible)*cell:.2f}" lengthAdjust="spacingAndGlyphs">'
                          f'{escape(visible.replace(" ", chr(160)))}</text>')
    return (f'<g fill="{color}" font-family="monospace" font-size="{font_size:.2f}" '
            'xml:space="preserve">' + ''.join(output) + '</g>')


def letter_plate(word, font, width, height):
    box = font.getbbox(word)
    mask = Image.new('L', (box[2]-box[0], box[3]-box[1]))
    ImageDraw.Draw(mask).text((-box[0], -box[1]), word, font=font, fill=255)
    cols, lines = round(width/min(1.9,height/25)), round(height/min(3.2,height/18))
    mask = mask.resize((cols, lines), Image.Resampling.LANCZOS)
    chars = 'xW#M@%+'
    rows = [''.join(chars[(x*3+y*5) % len(chars)] if mask.getpixel((x,y)) > 88 else ' '
                    for x in range(cols)) for y in range(lines)]
    return glyph_rows(rows, width, height, 'currentColor', height/lines*1.23)


def portrait(photo):
    # Outline in coordinates of a 378 x 420 reference of the supplied photograph.
    plane = ImageOps.exif_transpose(Image.open(photo)).convert('L').resize((756,840))
    outline = [(72,352),(85,313),(101,280),(118,245),(143,220),(175,199),(187,187),
               (177,177),(171,155),(169,138),(169,118),(159,98),(156,84),(163,66),
               (179,55),(197,49),(216,47),(235,51),(249,59),(263,73),(269,93),
               (268,112),(264,125),(269,127),(266,148),(259,157),(258,171),(253,183),
               (271,194),(292,209),(307,229),(316,254),(321,282),(317,315),(311,352)]
    matte = Image.new('L', plane.size)
    ImageDraw.Draw(matte).polygon([(2*x,2*y) for x,y in outline], fill=255)
    crop = (176,76,650,630)
    size = (164,100)
    tone = ImageOps.autocontrast(plane.crop(crop),cutoff=1).filter(
        ImageFilter.UnsharpMask(3,160,2)).resize(size, Image.Resampling.LANCZOS)
    mask = matte.crop(crop).resize(size,Image.Resampling.LANCZOS)
    ramp = '.,:;i!+xcoO0Q%M@'
    rows = []
    for y in range(size[1]):
        row = ''
        for x in range(size[0]):
            if mask.getpixel((x,y)) < 120:
                row += ' '
                continue
            value = (tone.getpixel((x,y))/255)**.84
            row += ramp[round(value*(len(ramp)-1))]
        rows.append(row)
    palette = ['#2e4464','#4d738c','#73a1b9','#9ac6db','#c0e6f3','#e9faff']
    chunks = []
    for y,row in enumerate(rows):
        start = len(row)-len(row.lstrip())
        visible = row.strip()
        if not visible:
            continue
        def shade(char):
            return min(5, max(0,ramp.find(char))*6//len(ramp))
        spans = ''.join(f'<tspan fill="{palette[k]}">{escape("".join(chars).replace(" ",chr(160)))}</tspan>'
                        for k,chars in groupby(visible,key=shade))
        chunks.append(f'<text x="{start*310/164:.2f}" y="{(y+.85)*3.6:.2f}" '
                      f'textLength="{len(visible)*310/164:.2f}" lengthAdjust="spacingAndGlyphs">{spans}</text>')
    motion = '<style>@media(prefers-reduced-motion:no-preference){text:nth-child(7n){animation:drift 9s ease-in-out infinite}@keyframes drift{50%{opacity:.8}}}</style>'
    body = motion + '<g font-family="monospace" font-size="4.3">' + ''.join(chunks) + '</g>'
    return svg(310,360,'Brammawaxanan, rendered from his photograph',body)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('photo')
    parser.add_argument('font')
    args = parser.parse_args()
    font = ImageFont.truetype(args.font, 100)
    (ART/'portrait.svg').write_text(portrait(args.photo))
    names = [('name','Brammawaxanan',576,65),('surname','Sivanantharajah',558,65),
             ('role','AI/ML Engineer & Data Scientist',470,28),('work','Selected work',395,50),
             ('practice','Engineering practice',510,46),('trajectory','Trajectory',290,49)]
    for slug,word,w,h in names:
        body = letter_plate(word,font,w,h)
        if slug in {'work','practice','trajectory'}:
            body = (f'<rect width="640" height="84" rx="7" fill="{NAVY}"/>'
                    f'<g transform="translate(20 17)" color="#bdeaff">{body}</g>'
                    '<path d="M570 53l12-20 12 20 12-20 12 20" stroke="#728cca" fill="none"/>')
            w,h = 640,84
        else:
            body = f'<g color="#caf0ff">{body}</g>'
        body = ('<style>@media(prefers-reduced-motion:no-preference){'
                'text:nth-child(6n){animation:glint 12s ease-in-out infinite}'
                '@keyframes glint{50%{opacity:.70}}}</style>'+body)
        (ART/f'{slug}.svg').write_text(svg(w,h,word,body))


if __name__ == '__main__':
    main()
