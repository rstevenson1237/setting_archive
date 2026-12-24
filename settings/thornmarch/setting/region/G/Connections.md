# Connections of G Goblin Hold

```kdl
Connection G.1 to="E.3" type="Open" bearing="east" distance="20 feet"
Connection G.1 to="G.2" type="Crude"
Connection G.2 to="G.1" type="Crude"
Connection G.2 to="G.3" type="Crude"
Connection G.3 to="G.2" type="Crude"
Connection G.2 to="G.4" type="Wooden"
Connection G.4 to="G.2" type="Wooden"
Connection G.2 to="G.5" type="Wooden"
Connection G.5 to="G.2" type="Wooden"
Connection G.2 to="G.6" type="Banded"
Connection G.6 to="G.2" type="Banded"
Connection G.5 to="H.5" type="Stone" bearing="north" distance="50 yards" orientation="behind new stones" { Secret trigger="pull out loose stones" tell="newer stones, fresh mortar" knows="neither tribe" fact="each tribe thinks it ends at its wall" }
```
