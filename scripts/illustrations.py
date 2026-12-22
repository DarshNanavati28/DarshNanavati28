"""Original vector illustrations and the four-frame island walker."""


def traveler(animated=True):
    # Each character is a pixel. All four poses share the hat, face and pack.
    upper = (
        "......NNNNN.....",
        ".....NCCCCCN....",
        ".....NCGGCCNNN..",
        "....NNNNNNNNNN..",
        ".....NBBSSNS....",
        ".....NBSSSNN....",
        "......NSSSSSN...",
        ".......NSSSN....",
        "...NNNNNSSN.....",
        "..NCCCNWWWWN....",
        "..NCGCNWTWWTN...",
        "..NCCCNWTWWTN...",
        "..NCRCNWTTWTN...",
        "..NCRCNWWWTN....",
        "...NNNNNNNNN....",
    )
    strides = (
        ("......NBBBDN....",".....NBBNDDN....","....NBBN.NDDN...","...NBBN...NDDN..","..NNNN.....NNNN.","..NWWN.....NWWN."),
        ("......NBBBDN....","......NBBNDN....","......NBBNDDN...","......NBBNNDDN..","......NNNN.NWN..","......NWWN......"),
        ("......NDDDBN....",".....NDDNBBN....","....NDDN.NBBN...","...NDDN...NBBN..","..NNNN.....NNNN.","..NWWN.....NWWN."),
        ("......NDDDBN....","......NDDNBN....","......NDDNBBN...","......NDDNNBBN..","......NNNN.NWN..","......NWWN......"),
    )
    colors = {"N":"#172e33", "C":"#ff7648", "G":"#ffe688", "S":"#dd9c60",
              "B":"#52434a", "D":"#29575b", "W":"#fff3cc", "T":"#48a799", "R":"#c04b36"}
    # Pixel-wide paths keep the sprite sharp at any banner scale.
    poses = []
    for index, stride in enumerate(strides):
        pixels = {symbol: [] for symbol in colors}
        for y, row in enumerate(upper + stride):
            for x, symbol in enumerate(row):
                if symbol in pixels:
                    pixels[symbol].append(f"M{x} {y}h1v1h-1z")
        shapes = "".join(f'<path fill="{colors[k]}" d="{"".join(p)}"/>' for k,p in pixels.items())
        arm_x = (12, 11, 6, 9)[index]
        shapes += (f'<path d="M9 11v2h{arm_x-9}v2" fill="none" stroke="#172e33" stroke-width="3"/>'
                   f'<rect x="{arm_x-1}" y="14" width="2" height="2" fill="#e9ad70"/>')
        poses.append(f'<g class="pose p{index}" opacity="{int(index == 0)}">{shapes}</g>')
    css = """
      .hike { transform:translate(147px,-11px) }

        .hike { animation:trail 26s linear infinite }
        .facing { animation:turn 26s step-end infinite }
        .pose { animation:stride .8s step-end infinite }
        .p1 { animation-delay:-.6s } .p2 { animation-delay:-.4s } .p3 { animation-delay:-.2s }
        @keyframes stride { 0%,100% {opacity:1} 25% {opacity:0} }
        @keyframes turn { 0%,100% {transform:translateX(0) scaleX(1)}
                         50% {transform:translateX(16px) scaleX(-1)} }
        @keyframes trail { 0%,100% {transform:translate(0,0)}
          12.5%,87.5% {transform:translate(121px,-8px)}
          25%,75% {transform:translate(242px,-23px)}
          37.5%,62.5% {transform:translate(363px,-25px)}
          50% {transform:translate(484px,-40px)} }
    """
    if not animated:
        css = ".hike { transform:translate(147px,-11px) }"
    return (f'<style>{css}</style><g transform="translate(538 332)"><g class="hike">'
            '<ellipse cx="22" cy="59" rx="20" ry="3" fill="#173333" opacity=".32"/>'
            '<g transform="scale(2.8)" shape-rendering="crispEdges"><g class="facing">'
            + "".join(poses) + '</g></g></g></g>')


# Card palettes use the same ink and paper family as the island print.
# Each tuple holds the body, illustration panel, text and accent colors.
PALETTES = {
    "devices": ("#183e3a", "#a9d8c1", "#fff4d8", "#b2dec6"),
    "chess": ("#fff0cc", "#f3bd74", "#273c37", "#6b5234"),
    "redirect": ("#f1eada", "#a9cace", "#153f45", "#32606a"),
    "glass": ("#253542", "#e9aaa0", "#fff1d9", "#ffc2ab"),
    "saturn": ("#143e3c", "#103331", "#fff4d8", "#a6d9bb"),
}


def devices():
    return """
    <ellipse cx="239" cy="120" rx="115" ry="7" fill="#70a797"/>
    <g stroke="#234b47" stroke-width="3" stroke-linejoin="round">
    <rect x="155" y="27" width="125" height="81" rx="6" fill="#567f72"/>
    <rect x="162" y="34" width="111" height="64" rx="2" fill="#ffedc9"/>
    <path d="M156 106h124l18 10-4 4H140l-3-4z" fill="#e4dabc"/>
    <path d="M183 57h20l6 6h35v22h-61z" fill="#e98a4e"/>
    <path d="M183 66h62l-4 19h-58z" fill="#ffbd66"/>
    <rect x="278" y="53" width="42" height="69" rx="6" fill="#285953"/>
    <rect x="282" y="59" width="34" height="53" rx="2" fill="#e4efc9" stroke-width="1"/>
    <path d="m290 87 7 7 11-16" fill="none" stroke="#458974"/>
    </g><path d="M254 45q30-34 47-3" fill="none" stroke="#37766a" stroke-width="2" stroke-dasharray="3 4"/>
    <path d="m296 41 7 4 1-8" fill="none" stroke="#37766a" stroke-width="2"/>
    """


def chess():
    squares = "".join(f'<rect x="{x*15}" y="{y*15}" width="15" height="15"/>'
                      for x in range(8) for y in range(8) if (x+y)%2 == 0)
    return f"""
    <path d="m132 93 106-42 110 43-106 45z" fill="#915b40"/>
    <g transform="matrix(.89 -.35 .9 .35 132 90)"><rect width="120" height="120" fill="#fff0c7"/>
    <g fill="#af8052">{squares}</g></g>
    <g stroke="#25463f" stroke-width="3.5" stroke-linejoin="round">
    <path d="M209 103q2-21 20-40l-13 5-14-7 14-17 10-11 2-12 9 8 7-10 4 13q28 14 18 53l-4 18z" fill="#416b58"/>
    <path d="m212 103-6 8h60l-5-8zm13-64 7-5" fill="#f7d49c"/>
    </g><path d="M250 40q16 17 5 41" fill="none" stroke="#82a77d" stroke-width="4"/>
    <circle cx="228" cy="45" r="2.4" fill="#fff2cc"/>
    """


def redirect():
    return """
    <g stroke="#254c53" stroke-width="3" stroke-linejoin="round">
    <path d="M135 29h135l9 10v38H135z" fill="#618e92"/>
    <rect x="130" y="24" width="143" height="48" rx="4" fill="#fff0cd"/>
    <path d="M139 35h61m-61 8h108m-108 8h88m-88 8h101" stroke="#709195" stroke-width="2"/>
    <path d="M172 80v20h42m-10-8 10 8-10 8" fill="none"/>
    <rect x="223" y="80" width="116" height="39" rx="4" fill="#4f7778"/>
    <rect x="219" y="76" width="116" height="39" rx="4" fill="#274c50"/>
    </g><text x="277" y="101" text-anchor="middle" font-family="monospace" font-size="16" fill="#fff0cd">6exy5ek2</text>
    """


def glass():
    return """
    <g fill="none" stroke="#b4736f" stroke-width="1.8"><ellipse cx="240" cy="74" rx="95" ry="40"/>
    <ellipse cx="240" cy="74" rx="123" ry="19" transform="rotate(-13 240 74)"/></g>
    <g stroke="#243f46" stroke-width="3.5" stroke-linejoin="round">
    <path d="m240 12 46 16-4 44q-5 32-42 54-37-22-42-54l-4-44z" fill="#1f5055"/>
    <path d="m240 22 35 12-2 33-33 47-33-47-2-33z" fill="#92bcb4"/>
    <path d="m240 22-15 44 15 48 17-48z" fill="#f4dcad" stroke-width="2"/>
    <path d="m205 34 20 32-18 1m50-1 18-32m-18 32 16 1" fill="none" stroke-width="2"/>
    </g><path d="m232 69 7 7 12-18" stroke="#214b4c" stroke-width="4" fill="none"/>
    """
