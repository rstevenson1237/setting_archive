# Maps

This setting's maps: the sheets, what the site and PDF show, and how they are drawn.
`templates/setting/Maps.md` says what each line takes.

```kdl
maps {
  origin Sands
  sheet Sands square="25 yards" extent="1200 by 1200 yards" regions="A"
  show sheets=regions wild=yes elevation=yes
  look dungeon hatch=none rock=solid wall=1.5 rock-color="#a9824c" floor="#f6ecd6" ink="#3a2a18" grid="#c9b48c" wall-color="#3a2a18"
}
```
