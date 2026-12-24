# Design of H Orc Warren

The Rokmok's warren of gutted makers' halls at the head of the west wall, with pens, a feast hall and a still.

```kdl
Design H.a xyz="0,0,0" corridors=few runs=short course=straight style=built height=14 who="The Rokmok, Orc" locations="H.1, H.2, H.3, H.4, H.5, H.6" seed=1 hull="poly -100,80 90,80 90,-70 -100,-70" approved="2026-12-24"
Room H.1 width=40 length=30
Room H.2 width=80 length=40
Room H.3 width=10 length=60 shape=hall
Room H.4 width=40 length=30
Room H.5 width=50 length=10 shape=hall
Room H.6 width=40 length=40 shape=cave
Route H.a ends="H.1:east, H.a:east" door=none
Route H.a ends="H.1, H.2" door=arch
Route H.a ends="H.2, H.3" door=door
Route H.a ends="H.2, H.4" door=arch
Route H.a ends="H.2, H.6" door=door
Route H.a ends="H.4, H.5" door=none
Route H.a ends="H.5, G.5" door=secret
Place H.1 xyz="50,-45" outline="rect 40 30" shape=rect
Place H.2 xyz="0,0" outline="rect 80 40" shape=rect
Place H.3 xyz="-55,0" outline="rect 10 60" shape=hall
Place H.4 xyz="0,-45" outline="rect 40 30" shape=rect
Place H.5 xyz="-55,-45" outline="rect 50 10" shape=hall
Place H.6 xyz="0,50" outline="rect 40 40" shape=cave
Link H.1 to="H.2" kind=passage
Link H.2 to="H.3" kind=passage
Link H.2 to="H.4" kind=passage
Link H.2 to="H.6" kind=passage
Link H.4 to="H.5" kind=passage
```
