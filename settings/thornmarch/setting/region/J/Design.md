# Design of J Gnoll Den

The Kurzun's den on the east wall above the hobgoblins, with pens of captives, some of them hirelings or kin of a party's, and the key to the maze.

```kdl
Design J.a xyz="0,0,0" corridors=few runs=short course=winding style=natural height=25 who="The Kurzun, Gnoll" locations="J.1, J.2, J.3, J.4, J.5" seed=2 hull="poly -120,110 70,110 70,-120 -120,-120" approved="2026-12-24"
Room J.1 width=30 length=40 shape=cave
Room J.2 width=10 length=50 shape=cave
Room J.3 width=120 length=120 shape=cave
Room J.4 width=30 length=20 shape=cave
Room J.5 width=40 length=40 shape=cave
Route J.a ends="J.1:west, J.a:west" door=none
Route J.a ends="J.1, J.2" door=none
Route J.a ends="J.1, J.3" door=none
Route J.a ends="J.3, J.4" door=none
Route J.a ends="J.3, J.5" door=door
Route J.a ends="J.4, I.3" door=secret
Place J.1 xyz="-85,0" outline="rect 30 40" shape=cave
Place J.2 xyz="-75,-55" outline="rect 10 50" shape=cave
Place J.3 xyz="0,0" outline="rect 120 120" shape=cave
Place J.4 xyz="5,80" outline="rect 30 20" shape=cave
Place J.5 xyz="0,-90" outline="rect 40 40" shape=cave
Link J.1 to="J.2" kind=passage
Link J.1 to="J.3" kind=passage
Link J.3 to="J.4" kind=passage
Link J.3 to="J.5" kind=passage
```
