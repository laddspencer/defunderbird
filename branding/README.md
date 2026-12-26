# defunderbird branding

The defunderbird logo: a piggy-bank bird whose coin slot is taped shut, with an envelope for a wing.

- `defunderbird-icon.svg`: the full launcher icon (512x512).
- `defunderbird-monochrome.svg`: the silhouette used for themed icons and notifications.
- `generate_logo.py`: defines the shapes once and writes both SVGs and the Android vector drawables.

To regenerate after changing the design:

```
python3 branding/generate_logo.py /tmp/defunderbird-logo
cp /tmp/defunderbird-logo/res/drawable/*.xml app-thunderbird/src/main/res/drawable/
```

The launcher PNGs in `app-thunderbird/src/main/res/mipmap-*/` are renders of `defunderbird-icon.svg`
at 48, 72, 96, 144 and 192 pixels.
