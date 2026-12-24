# Design of F Kobold Warren

The Gubak's warren of dug passages on the west wall, nearest the ravine's mouth.

```kdl
Design F.a xyz="0,0,0" corridors=few runs=short course=winding style=natural height=10 who="The Gubak, Kobold" locations="F.1, F.2, F.3, F.4, F.5" seed=1 hull="poly -50,60 60,60 60,-30 -50,-30" approved="2026-12-24"
Room F.1 width=40 length=10 shape=cave
Room F.2 width=40 length=10 shape=cave
Room F.3 width=30 length=30 shape=cave
Room F.4 width=20 length=20 shape=cave
Room F.5 width=20 length=20 shape=cave
Route F.a ends="F.1:east, F.a:east" door=none
Route F.a ends="F.1, F.2" door=none
Route F.a ends="F.2, F.3" door=none
Route F.a ends="F.3, F.4" door=door
Route F.a ends="F.3, F.5" door=door
Place F.1 xyz="0,45" outline="rect 40 10" shape=cave
Place F.2 xyz="0,25" outline="rect 40 10" shape=cave
Place F.3 xyz="5,-5" outline="rect 30 30" shape=cave
Place F.4 xyz="-30,0" outline="rect 20 20" shape=cave
Place F.5 xyz="40,0" outline="rect 20 20" shape=cave
Link F.1 to="F.2" kind=passage
Link F.2 to="F.3" kind=passage
Link F.3 to="F.4" kind=passage
Link F.3 to="F.5" kind=passage
```
