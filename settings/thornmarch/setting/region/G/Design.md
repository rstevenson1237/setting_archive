# Design of G Goblin Hold

The Zhakuk's hold on the west wall above the kobolds, with the Wolves they keep in a kennel.

```kdl
Design G.a xyz="0,0,0" corridors=few runs=short course=winding style=natural height=25 who="The Zhakuk, Goblin" locations="G.1, G.2, G.3, G.4, G.5, G.6" seed=1 hull="poly -110,100 90,100 90,-100 -110,-100" approved="2026-12-24"
Room G.1 width=40 length=20 shape=cave
Room G.2 width=90 length=90 shape=cave
Room G.3 width=20 length=60 shape=cave
Room G.4 width=30 length=20 shape=cave
Room G.5 width=30 length=20 shape=cave
Room G.6 width=40 length=40 shape=cave
Route G.a ends="G.1:east, G.a:east" door=none
Route G.a ends="G.1, G.2" door=none
Route G.a ends="G.2, G.3" door=none
Route G.a ends="G.2, G.4" door=door
Route G.a ends="G.2, G.5" door=door
Route G.a ends="G.2, G.6" door=door
Route G.a ends="G.5, H.5" door=secret
Place G.1 xyz="0,-70" outline="rect 40 20" shape=cave
Place G.2 xyz="-5,-5" outline="rect 90 90" shape=cave
Place G.3 xyz="60,0" outline="rect 20 60" shape=cave
Place G.4 xyz="-45,60" outline="rect 30 20" shape=cave
Place G.5 xyz="-75,0" outline="rect 30 20" shape=cave
Place G.6 xyz="0,70" outline="rect 40 40" shape=cave
Link G.1 to="G.2" kind=passage
Link G.2 to="G.3" kind=passage
Link G.2 to="G.4" kind=passage
Link G.2 to="G.5" kind=passage
Link G.2 to="G.6" kind=passage
```
