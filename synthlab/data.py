"""Facts about the FM-1. Words the device shows on its screen stay in English in every
language. The drum tables below are unused by the SHRUB book (SHRUB has no drum track)."""

# Action colours for the numbered dots. Labels are translated in strings.yaml (actions:).
ACTIONS = {
    'tap': '#FF3D6E', 'press': '#FF3D6E', 'hold': '#7A3CF5', 'turn': '#0FA3E6', 'look': '#12B76A',
}

PART_COLOURS = {0: '#1f2126', 1: '#2F7BFF', 2: '#FF6A1A', 3: '#B84DFF', 4: '#19B36B', 5: '#E0A800', 6: '#FF3D6E'}
TRACK_COLOURS = {1: '#2F7BFF', 2: '#19B36B', 3: '#E0A800', 4: '#FF6A1A'}

# Drum track: white key -> sound (SLOOP 2.8, track 4 played from the keys)
DRUMS = ['KICK', 'KICK 2', 'SNARE', 'CLAP', 'HAT', 'OPEN HAT', 'PEDAL HAT', 'RIM', 'SNARE 2',
         'LOW TOM', 'HI TOM', 'CRASH', 'RIDE', 'SHAKER', 'CONGA', 'COWBELL']
DRUM_COLOURS = ['#FF6A1A', '#FF8A3D', '#2F7BFF', '#B84DFF', '#19B36B', '#0E9AA7', '#4CC38A', '#FF3D6E',
                '#5B95FF', '#8B5E3C', '#A87650', '#D9A400', '#C98B00', '#7D8590', '#9A6B4F', '#5A6270']
DRUM_SHORT = ['KICK', 'KICK 2', 'SNARE', 'CLAP', 'HAT', 'OPEN', 'PEDAL', 'RIM', 'SNR2', 'TOM L', 'TOM H',
              'CRASH', 'RIDE', 'SHAKE', 'CONGA', 'BELL']

# SHRUB 1.55 drums, XOX mode: black keys B1-B11 pick the first 11 drums (RIM only with SELECT)
GRID_SOUNDS = {
    'KICK 1': (1, '#FF6A1A'), 'KICK 2': (2, '#FF8A3D'), 'SNARE 1': (3, '#2F7BFF'),
    'CLAP': (4, '#B84DFF'), 'SNARE 2': (5, '#5B95FF'), 'LO TOM': (6, '#8B5E3C'),
    'CL HAT': (7, '#19B36B'), 'HI TOM': (8, '#A87650'), 'COWBELL': (9, '#5A6270'),
    'FM PERC': (10, '#D9A400'), 'OP HAT': (11, '#0E9AA7'),
}
BLACK_KEY_SHORT = ['KICK1', 'KICK2', 'SNR1', 'CLAP', 'SNR2', 'LTOM', 'CHAT', 'HTOM', 'BELL', 'FM', 'OHAT']
BLACK_KEY_SOUND = list(GRID_SOUNDS)

# Hold FX + white key
PUNCH_FX = ['loop 1/4', 'loop 1/8', 'loop 1/16', 'loop 1/32', 'stutter', 'reverse', 'tape stop', 'half speed',
            'low sweep', 'high sweep', 'phone', 'bit crush', 'alias', 'gate', 'echo', 'wobble']
