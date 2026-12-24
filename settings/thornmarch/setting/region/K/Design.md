# Design of K Bugbear Den

The Zurnaz's den in the dry fork off the east wall, paid by the Black Altar to keep the fork and collect the tithe.

```kdl
Design K.a xyz="0,0,0" corridors=few runs=short course=winding style=natural height=20 who="The Zurnaz, Bugbear" locations="K.1, K.2, K.3, K.4, K.5" seed=4 hull="poly -70,60 60,60 60,-30 -70,-30" approved="2026-12-24"
Room K.1 width=20 length=20 shape=cave
Room K.2 width=30 length=30 shape=cave
Room K.3 width=30 length=30 shape=round
Room K.4 width=10 length=30 shape=cave
Room K.5 width=40 length=30 shape=cave
Route K.a ends="K.1:west, K.a:west" door=none
Route K.a ends="K.1, K.3" door=none
Route K.a ends="K.3, K.2" door=door
Route K.a ends="K.3, K.5" door=none
Route K.a ends="K.5, K.4" door=secret
Route K.a ends="K.4, M.14" door=door stair=up
Place K.1 xyz="-40,0" outline="rect 20 20" shape=cave
Place K.2 xyz="35,-5" outline="rect 30 30" shape=cave
Place K.3 xyz="-5,-5" outline="rect 30 30" shape=round
Place K.4 xyz="35,35" outline="rect 10 30" shape=cave
Place K.5 xyz="0,35" outline="rect 40 30" shape=cave
Link K.1 to="K.3" kind=passage
Link K.2 to="K.3" kind=passage
Link K.3 to="K.5" kind=passage
Link K.4 to="K.5" kind=passage
```
