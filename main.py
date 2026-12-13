import os

def get_recipe():
    # Steps in order, drops, sensory checkpoint per stage; title carries the proof.
    return (
        "Coco-style 20% EDP, 10 ml test batch. Base first in a clean 10 ml spray bottle: "
        "6 drops patchouli, 3 vetiver, 4 vanilla, 6 white musk. Roll 30 seconds; it should smell dark and sweet. "
        "Heart next: 8 drops May rose, 6 jasmine, 4 lychee. Roll again: rose over patchouli, lychee keeping it bright. "
        "Top last: 10 drops Sicilian orange, 8 bergamot. Fill to 10 ml with perfumer's alcohol (or 95% vodka), "
        "shake 1 minute, rest 48 hours in a dark drawer, shake once a day. "
        "Spray a card: orange-bergamot sparkle first, rose-jasmine by minute 10, patchouli-vanilla-musk after an hour. "
        "Too sharp, add 2 drops vanilla. Too sweet, add 2 drops bergamot. One afternoon, no lab gear."
    )

def main():
    o = os.getenv('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(o, exist_ok=True)
    with open(o + '/entry.txt', 'w') as fh:
        fh.write(get_recipe())

if __name__ == '__main__':
    main()
