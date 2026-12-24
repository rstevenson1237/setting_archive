# Maps

This setting's maps: the sheets, what the site and PDF show, and how they are drawn.
`templates/setting/Maps.md` says what each line takes.

```kdl
maps {
  sheet Frontier square="200 yards" extent="14 by 15 miles" regions="A B C D E"
  sheet Ravine square="10 yards" extent="240 by 540 yards" regions="E"
  sheet Keep square="10 feet" extent="220 by 180 yards" regions="A"
  show sheets=locations wild=yes elevation=no
  climate snow=no desert=no moisture=0.6 roughness=0.3 relief=0.2 rivers=2
  look dungeon hatch=full wall=2.5
  look settlement theme=color
  look terrain theme=color
}
```
