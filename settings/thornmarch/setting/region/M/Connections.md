# Connections of M Thalosae

```kdl
Connection M.1 to="E.9" type="Archway" bearing="south" distance="50 feet" climb=-30 orientation="fifty steps down"
Connection M.1 to="M.2" type="Banded"
Connection M.2 to="M.1" type="Banded"
Connection M.2 to="M.3" type="Wooden" bearing="south-south-west" distance="58 feet"
Connection M.3 to="M.2" type="Wooden" bearing="north-north-east" distance="58 feet"
Connection M.2 to="M.4" type="Archway" bearing="west" distance="116 feet"
Connection M.4 to="M.2" type="Archway" bearing="east" distance="116 feet"
Connection M.3 to="M.5" type="Wooden"
Connection M.5 to="M.3" type="Wooden"
Connection M.4 to="M.5" type="Wooden"
Connection M.5 to="M.4" type="Wooden"
Connection M.5 to="M.14" type="Wooden" { Secret trigger="push the black hanging" tell="soot on the cloth" knows="Veck and the Zurnaz" }
Connection M.14 to="M.5" type="Wooden"
Connection M.14 to="K.4" type="Stone" bearing="south-west" distance="120 feet" climb=-120
Connection M.2 to="M.6" type="Archway" bearing="south-east" distance="39 feet" climb=-40
Connection M.6 to="M.2" type="Archway" bearing="north-west" distance="39 feet" climb=40
Connection M.6 to="M.7" type="Archway"
Connection M.7 to="M.6" type="Archway"
Connection M.7 to="M.8" type="Open"
Connection M.8 to="M.7" type="Open"
Connection M.7 to="M.9" type="Stone"
Connection M.9 to="M.7" type="Stone"
Connection M.13 to="M.8" type="Stone"
Connection M.8 to="M.13" type="Stone" { Secret trigger="press the emptiest niche" tell="dust-free streaks on floor" knows="nobody" }
Connection M.13 to="L.5" type="Archway" bearing="south" distance="120 feet" climb=-120
Connection M.5 to="M.10" type="Archway" bearing="east-south-east" distance="76 feet"
Connection M.10 to="M.5" type="Archway" bearing="west-north-west" distance="76 feet"
Connection M.9 to="M.10" type="Stone" bearing="south-south-east" distance="11 feet" climb=40
Connection M.10 to="M.9" type="Stone" bearing="north-north-west" distance="11 feet" climb=-40
Connection M.10 to="M.11" type="Iron" { Lock key="The Sanctum Key" }
Connection M.11 to="M.10" type="Iron"
Connection M.11 to="M.12" type="Stone" { Lock key="The Vault Key" }
Connection M.12 to="M.11" type="Stone"
```
