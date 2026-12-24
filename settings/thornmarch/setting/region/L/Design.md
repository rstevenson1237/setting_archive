# Design of L The Maze

A maze of makers' passages in the cliff's foot at the ravine's head, the way up to the shrine running out of its far end.

```kdl
Design L.a xyz="0,0,0" corridors=few runs=short course=winding style=built height=25 who="Tanglehorn the Keeper" locations="L.1, L.2, L.3, L.4, L.5" seed=4 hull="poly -100,40 70,40 70,-90 -100,-90" approved="2026-12-24"
Room L.1 width=20 length=20
Room L.2 width=40 length=40
Room L.3 width=50 length=50 shape=round
Room L.4 width=60 length=20
Room L.5 width=50 length=40 shape=cave
Route L.a ends="L.1:south, L.a:south" door=locked
Route L.a ends="L.1, L.2" door=arch
Route L.a ends="L.2, L.3" door=none
Route L.a ends="L.2, L.4" door=none
Route L.a ends="L.3, L.5" door=arch
Route L.a ends="L.4, L.5" door=none
Route L.a ends="L.5, M.13" door=arch stair=up
Place L.1 xyz="40,0" outline="rect 20 20" shape=rect
Place L.2 xyz="0,0" outline="rect 40 40" shape=rect
Place L.3 xyz="-55,5" outline="rect 50 50" shape=round
Place L.4 xyz="0,-40" outline="rect 60 20" shape=rect
Place L.5 xyz="-65,-50" outline="rect 50 40" shape=cave
Link L.1 to="L.2" kind=passage
Link L.2 to="L.3" kind=passage
Link L.2 to="L.4" kind=passage
Link L.3 to="L.5" kind=passage
Link L.4 to="L.5" kind=passage
```
