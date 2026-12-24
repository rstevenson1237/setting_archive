# Design of M Thalosae

The makers' first shrine, cut into the cliff above the maze and reopened by the Black Altar five years ago, in four blocks: the stair-hall and outer shrine, the priests' cells and refectory, the crypts, and the sanctum and vault.

```kdl
Design M.a xyz="0,0,0" corridors=few runs=short course=straight style=built height=14 who="The Black Altar, Veck the Hollow" locations="M.1, M.2" seed=1 hull="poly -80,60 30,60 30,-60 -80,-60"
Room M.1 width=40 length=40
Room M.2 width=40 length=80
Route M.a ends="M.1:south, M.a:south" door=arch
Route M.a ends="M.1, M.2" door=door
Design M.b xyz="0,0,0" corridors=few runs=short course=straight style=built height=14 who="The Black Altar, Veck the Hollow" locations="M.3, M.4, M.5, M.14" seed=1 hull="poly -60,60 40,60 40,-70 -60,-70"
Room M.3 width=20 length=60
Room M.4 width=50 length=30
Room M.5 width=30 length=30
Room M.14 width=10 length=10
Route M.b ends="M.3, M.5" door=door
Route M.b ends="M.4, M.5" door=door
Route M.b ends="M.5, M.14" door=secret
Design M.c xyz="0,0,-40" corridors=few runs=short course=straight style=built height=14 who="The Black Altar, Veck the Hollow" locations="M.6, M.7, M.8, M.9, M.13" seed=3 hull="poly -30,80 60,80 60,-80 -30,-80"
Room M.6 width=40 length=10 shape=hall
Room M.7 width=20 length=60
Room M.8 width=20 length=70
Room M.9 width=30 length=30 shape=round
Room M.13 width=10 length=10
Route M.c ends="M.6, M.7" door=arch
Route M.c ends="M.7, M.8" door=none
Route M.c ends="M.7, M.9" door=door
Route M.c ends="M.13, M.8" door=door
Design M.d xyz="0,0,0" corridors=few runs=short course=straight style=built height=14 who="The Black Altar, Veck the Hollow" locations="M.10, M.11, M.12" seed=1 hull="poly -50,90 50,90 50,-80 -50,-80"
Room M.10 width=20 length=10 shape=hall
Room M.11 width=80 length=80
Room M.12 width=30 length=30
Route M.d ends="M.10, M.11" door=locked
Route M.d ends="M.11, M.12" door=locked
Route M.a ends="M.2, M.3" door=door
Route M.a ends="M.2, M.4" door=arch
Route M.b ends="M.14, K.4" door=door stair=down
Route M.a ends="M.2, M.6" door=arch stair=down
Route M.c ends="M.13, L.5" door=arch stair=down
Route M.b ends="M.5, M.10" door=arch
Route M.c ends="M.9, M.10" door=door stair=up
Place M.1 xyz="-50,0" outline="rect 40 40" shape=rect
Place M.2 xyz="0,0" outline="rect 40 80" shape=rect
Link M.1 to="M.2" kind=passage
Link M.2 to="M.3" kind=passage
Link M.2 to="M.4" kind=passage
Link M.2 to="M.6" kind=passage
Place M.3 xyz="-30,20" outline="rect 20 60" shape=rect
Place M.4 xyz="-5,-35" outline="rect 50 30" shape=rect
Place M.5 xyz="5,5" outline="rect 30 30" shape=rect
Place M.14 xyz="-5,35" outline="rect 10 10" shape=rect
Link M.3 to="M.5" kind=passage
Link M.4 to="M.5" kind=passage
Link M.5 to="M.14" kind=passage
Link M.3 to="M.2" kind=passage
Link M.4 to="M.2" kind=passage
Link M.5 to="M.10" kind=passage
Place M.10 xyz="0,-55" outline="rect 20 10" shape=hall
Place M.11 xyz="0,0" outline="rect 80 80" shape=rect
Place M.12 xyz="5,65" outline="rect 30 30" shape=rect
Link M.10 to="M.11" kind=passage
Link M.11 to="M.12" kind=passage
Link M.10 to="M.5" kind=passage
Link M.10 to="M.9" kind=passage
Place M.6 xyz="0,-5" outline="rect 40 10" shape=hall
Place M.7 xyz="40,-10" outline="rect 20 60" shape=rect
Place M.8 xyz="10,45" outline="rect 20 70" shape=rect
Place M.9 xyz="5,-55" outline="rect 30 30" shape=round
Place M.13 xyz="-15,15" outline="rect 10 10" shape=rect
Link M.6 to="M.7" kind=passage
Link M.7 to="M.8" kind=passage
Link M.7 to="M.9" kind=passage
Link M.8 to="M.13" kind=passage
Link M.6 to="M.2" kind=passage
Link M.9 to="M.10" kind=passage
```
