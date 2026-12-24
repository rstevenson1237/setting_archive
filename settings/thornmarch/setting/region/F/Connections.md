# Connections of F Kobold Warren

```kdl
Connection F.1 to="E.2" type="Open" bearing="east" distance="20 feet"
Connection F.1 to="F.2" type="Crude"
Connection F.2 to="F.1" type="Crude"
Connection F.2 to="F.3" type="Crude" { Hazard type="Pit" damage="Lethal" test="Constitution" tests=2 wound="Piercing" { Secret trigger="step on thin boards" tell="boards patched with mud" knows="Nib and the kobolds" } }
Connection F.3 to="F.2" type="Crude"
Connection F.3 to="F.4" type="Wooden"
Connection F.4 to="F.3" type="Wooden"
Connection F.3 to="F.5" type="Wooden" { Hazard type="Hammer" damage="Lethal" test="Constitution" tests=1 wound="Crushing" { Secret trigger="swing the door" tell="wire at the jamb" knows="the kobolds" } }
Connection F.5 to="F.3" type="Wooden"
```
