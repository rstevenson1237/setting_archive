# Maps

This setting's maps: the sheets, what the site and PDF show, and how they are drawn.
`templates/setting/Maps.md` says what each line takes.

```kdl
maps {
  sheet Frontier square="200 yards" extent="14 by 15 miles" regions="A B C D E"
  sheet Ravine square="10 yards" extent="240 by 540 yards" regions="E"
  show sheets=locations wild=yes elevation=no
  look dungeon hatch=full wall=2.5
}
```
