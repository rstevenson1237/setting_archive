# Maps

This setting's maps: the sheets, what the site and PDF show, and how they are drawn.
`templates/setting/Maps.md` says what each line takes.

```kdl
maps {
  origin Sands
  sheet Sands square="25 yards" extent="1200 by 1200 yards" regions="A" ground=sand
  sheet Lake square="20 yards" extent="1000 by 1000 yards" regions="B" ground=rock
  show sheets=regions wild=yes elevation=yes
  climate snow=no desert=yes moisture=0.1 roughness=0.3 relief=0.2 rivers=0
  look dungeon hatch=none rock=solid wall=1.5 numbers=plain doors=bar rock-color="#a9824c" floor="#f6ecd6" ink="#3a2a18" grid="#c9b48c" wall-color="#3a2a18"
  look settlement theme=color
  look terrain theme=color
}
```
