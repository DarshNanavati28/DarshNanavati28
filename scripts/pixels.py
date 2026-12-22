"""Small bitmap alphabet shared by the island scene and README panels."""

from html import escape

ROWS = {
    'A':'0e11111f111111','B':'1e11111e11111e','C':'0f10101010100f',
    'D':'1e11111111111e','E':'1f10101e10101f','F':'1f10101e101010',
    'G':'0f10101711110f','H':'1111111f111111','I':'0e04040404040e',
    'J':'0702020212120c','K':'11121418141211','L':'1010101010101f',
    'M':'111b1515111111','N':'11191915131311','O':'0e11111111110e',
    'P':'1e11111e101010','Q':'0e11111115120d','R':'1e11111e141211',
    'S':'0f10100e01011e','T':'1f040404040404','U':'1111111111110e',
    'V':'11111111110a04','W':'1111111515150a','X':'11110a040a1111',
    'Y':'11110a04040404','Z':'1f01020408101f','0':'0e11131519110e',
    '1':'040c040404040e','2':'0e11010204081f','3':'1e01010e01011e',
    '4':'02060a121f0202','5':'1f10101e01011e','6':'0e10101e11110e',
    '7':'1f010204080808','8':'0e11110e11110e','9':'0e11110f01010e',
    ' ':'00000000000000','-':'0000001f000000','/':'01010204081010',
    '.':'00000000000c0c','&':'0c12140815120d','?':'0e110102040004'
}


def points(text):
    for i, c in enumerate(text.upper()):
        for y, row in enumerate(bytes.fromhex(ROWS.get(c, ROWS['?']))):
            for x in range(5):
                if row & (16 >> x):
                    yield i*6+x, y


def pixel_text(text, x, y, scale, color):
    path = ''.join(f'M{a} {b}h1v1h-1z' for a,b in points(text))
    return (f'<g transform="translate({x} {y}) scale({scale})"><path fill="{color}" '
            f'aria-label="{escape(text,quote=True)}" d="{path}"/></g>')
