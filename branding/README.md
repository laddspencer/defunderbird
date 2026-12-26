# defunderbird branding

The defunderbird logo is a pixel-art envelope on a terracotta background, drawn on a 16x16 grid.

- `generate_logo.py`: the pixel grid and palette, and the code that writes every output below.
- `defunderbird-icon.svg`: the full launcher icon on its background tile.
- `defunderbird-monochrome.svg`: the silhouette used for themed icons and notifications.

To change the design, edit `GRID` or `PALETTE` in `generate_logo.py`, then regenerate:

```
python3 branding/generate_logo.py /tmp/defunderbird-logo
cp /tmp/defunderbird-logo/defunderbird-*.svg branding/
cp /tmp/defunderbird-logo/res/drawable/*.xml app-thunderbird/src/main/res/drawable/
```

The launcher PNGs in `app-thunderbird/src/main/res/mipmap-*/` are renders of `defunderbird-icon.svg`
at 48, 72, 96, 144 and 192 pixels. They are only used on Android 7.x; newer versions use the adaptive icon.
