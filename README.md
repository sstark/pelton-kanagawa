# Kanagawa for Pelton

A [Pelton](https://pelton.app) port of [Kanagawa](https://github.com/rebelot/kanagawa.nvim)
by rebelot, the colour scheme inspired by Katsushika Hokusai's *The Great Wave off Kanagawa*.

![Kanagawa Wave, Dragon and Lotus in Pelton](preview.png)

| Flavor | Base | File |
| --- | --- | --- |
| **Wave** (default) | dark | `KanagawaWave.peltontheme` |
| **Dragon** | dark | `KanagawaDragon.peltontheme` |
| **Lotus** | light | `KanagawaLotus.peltontheme` |

## Install

Download a `.peltontheme` file, then in Pelton go to **Settings → Themes → Import theme**.

## Build from source

The sources and build script live at
<https://github.com/sstark/pelton-kanagawa>.

Each flavor lives in `source/<flavor>/` (`manifest.json`, `tokens/colors.json`,
`css/polish.css`); the bundled font, its `@font-face` CSS and the font tokens live
in `source/shared/` and go into every flavor. Rebuild the packs with:

```sh
python3 build.py
```

## Notes

- Uses [Noto Sans](https://notofonts.github.io/) for the interface and
  [Caskaydia Cove](https://github.com/eliheuer/caskaydia-cove) for monospace
  text. Both are bundled in every `.peltontheme`, so there's nothing to install.
- Pelton's own notices in an open message (blocked images, tracking pixels,
  unsubscribe, sender passport) are faded until you hover or tab to them, so the
  mail itself stands out (`css/reader.css`). A failed sender check stays at
  full strength.
- Unread mail shows a bold sender and subject and an accent-coloured dot
  (`css/list.css`).
- Selection colours are translucent, like Pelton's built-in themes, so text in a
  selected row stays visible whichever way a component layers the highlight.
- Selection uses Kanagawa's own visual-selection blues (`waveBlue1` / `waveBlue2`),
  and the dark flavors use its diff backgrounds (`winterGreen`, `winterYellow`,
  `winterRed`) for the success / warning / danger surfaces.
- Lotus status colours are darkened slightly from the original palette so they
  reach WCAG AA on the cream background.

## Credits

- Palette by [Tommaso Laurenzi (rebelot)](https://github.com/rebelot/kanagawa.nvim), MIT licensed.
- Scrollbar CSS adapted from the Catppuccin theme in the
  [Pelton theme gallery](https://github.com/peltonapp/themes) by Arne K., MIT licensed.
- UI font: [Noto Sans](https://github.com/notofonts/latin-greek-cyrillic) by the
  Noto Project Authors, licensed under the
  [SIL Open Font License 1.1](OFL-NotoSans.txt).
- Monospace font: [Caskaydia Cove](https://github.com/eliheuer/caskaydia-cove), a
  fork of Cascadia Code by Aaron Bell and Microsoft, licensed under the
  [SIL Open Font License 1.1](OFL-CaskaydiaCove.txt).
- Both licences also ship inside each theme under `assets/fonts/`. The theme's MIT
  licence does not cover the fonts.
