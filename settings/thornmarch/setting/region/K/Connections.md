# Connections of K Bugbear Den

```kdl
Connection K.1 to="E.7" type="Open" bearing="west" distance="50 yards" orientation="down the dry bed"
Connection K.1 to="K.3" type="Open"
Connection K.3 to="K.1" type="Open"
Connection K.3 to="K.2" type="Wooden"
Connection K.2 to="K.3" type="Wooden"
Connection K.3 to="K.5" type="Crude"
Connection K.5 to="K.3" type="Crude"
Connection K.5 to="K.4" type="Stone" { Secret trigger="break the plaster" tell="hollow sound, cracked seam" knows="the Zurnaz" fact="the back stair to the shrine" }
Connection K.4 to="K.5" type="Stone"
Connection K.4 to="M.14" type="Stone" bearing="north-east" distance="120 feet" climb=120
```
