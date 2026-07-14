notes = ['A', 'A#', 'B', 'C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#']

major_scale_intervals = [2, 2, 1, 2, 2, 2, 1]
minor_scale_intervals = [2, 1, 2, 2, 1, 2, 2]

def get_root():
    usr_in = input('Choose a root for the major scale: ').upper()
    return usr_in

def get_minor_scale(root):

    if root not in notes:
        raise ValueError(f"{root} is not a valid note")

    scale = [root]
    index = notes.index(root)

    for step in minor_scale_intervals:
        index = (index + step) % len(notes)
        scale.append(notes[index])
    return scale



def get_major_scale(root):

    if root not in notes:
        raise ValueError(f"{root} is not a valid note")
    
    scale = [root]
    index = notes.index(root)

    for step in major_scale_intervals:
        index = (index + step) % len(notes)
        scale.append(notes[index])
    return scale

def major_scale_root():
    try:
        root = get_root()
        scale = get_major_scale(root)
        print(scale)
    except ValueError as e:
        print(e)

def minor_scale_root():
    try:
        root = get_root()
        scale = get_minor_scale(root)
        print(scale)
    except ValueError as e:
        print(e)


minor_scale_root()
    