# SpeedReader

A rapid serial visual presentation (RSVP) speed reading application with ORP (Optimal Recognition Point) highlighting.

## Versions

### Python Desktop App (`speedreader.py`)
Native tkinter application with direct clipboard access.

```bash
python speedreader.py
```

**Features:**
- One-click clipboard paste - press `V` or click Paste to instantly load and start reading
- No permission prompts

### Web Version (`SpeedReader.html`)
Open in any browser. Requires manual paste (Ctrl+V) into text input due to browser security restrictions.

## Controls

| Action | Keyboard | Button |
|--------|----------|--------|
| Paste & Start | `V` | Paste |
| Play/Pause | `Space` | Play/Pause |
| Previous Word | `Left Arrow` | < |
| Next Word | `Right Arrow` | > |
| Speed Up | `Up Arrow` | Slider |
| Speed Down | `Down Arrow` | Slider |
| Skip to Start | `Home` | Skip Start |
| Skip to End | `End` | Skip End |

## ORP Highlighting

The Optimal Recognition Point (ORP) is highlighted in amber. This is the character your eye naturally focuses on when reading a word, allowing for faster comprehension without eye movement.

## Themes

Both versions support dark and light themes via the theme toggle button.
