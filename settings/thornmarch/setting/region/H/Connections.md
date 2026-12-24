# Connections of H Orc Warren

```kdl
Connection H.1 to="E.4" type="Open" bearing="east" distance="20 feet"
Connection H.1 to="H.2" type="Archway"
Connection H.2 to="H.1" type="Archway"
Connection H.2 to="H.3" type="Wooden"
Connection H.3 to="H.2" type="Wooden"
Connection H.2 to="H.4" type="Archway"
Connection H.4 to="H.2" type="Archway"
Connection H.2 to="H.6" type="Banded"
Connection H.6 to="H.2" type="Banded"
Connection H.4 to="H.5" type="Broken"
Connection H.5 to="H.4" type="Broken"
Connection H.5 to="G.5" type="Stone" bearing="south" distance="50 yards" orientation="behind the sacks" { Secret trigger="lift lowest stones" tell="cold draught, low down" knows="neither tribe" fact="each tribe thinks it ends at its wall" }
```
