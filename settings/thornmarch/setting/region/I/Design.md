# Design of I Hobgoblin Hold

The Burgnaz's hold on the east wall, behind a built wall, with barracks, an armoury and a warlord's hall; it keeps one of the two keys to the shrine.

```kdl
Design I.a xyz="0,0,0" corridors=few runs=short course=straight style=built height=14 who="The Burgnaz, Hobgoblin" locations="I.1, I.2, I.3, I.4, I.5, I.6" seed=1 hull="poly -80,90 110,90 110,-80 -80,-80" approved="2026-12-24"
Room I.1 width=20 length=10
Room I.2 width=60 length=60
Room I.3 width=70 length=20
Room I.4 width=30 length=10
Room I.5 width=60 length=20
Room I.6 width=70 length=30
Route I.a ends="I.1:west, I.a:west" door=door
Route I.a ends="I.1, I.2" door=arch
Route I.a ends="I.2, I.3" door=none
Route I.a ends="I.2, I.4" door=door
Route I.a ends="I.4, I.5" door=door
Route I.a ends="I.2, I.6" door=door
Route I.a ends="I.3, J.4" door=portcullis
Place I.1 xyz="-50,5" outline="rect 20 10" shape=rect
Place I.2 xyz="0,0" outline="rect 60 60" shape=rect
Place I.3 xyz="55,50" outline="rect 70 20" shape=rect
Place I.4 xyz="-5,45" outline="rect 30 10" shape=rect
Place I.5 xyz="-20,70" outline="rect 60 20" shape=rect
Place I.6 xyz="5,-55" outline="rect 70 30" shape=rect
Link I.1 to="I.2" kind=passage
Link I.2 to="I.3" kind=passage
Link I.2 to="I.4" kind=passage
Link I.2 to="I.6" kind=passage
Link I.4 to="I.5" kind=passage
```
