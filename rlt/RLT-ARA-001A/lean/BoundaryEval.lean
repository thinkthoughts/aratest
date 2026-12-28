import Std
-- Integer coordinates use exact common scales; no float conversion.
def strictTag (lo hi bound : Int) : String :=
  if lo > bound then "holds" else if hi ≤ bound then "violated" else "inconclusive"
def roundedTag (lo hi target2 q : Int) (identity : Bool := false) : String :=
  if identity || (target2-q < lo && hi < target2+q) then "holds"
  else if hi < target2-q || target2+q < lo then "violated" else "inconclusive"
-- N01–03 and N13–14, tenths scaled difference; q=1.
#eval [strictTag 39 41 0, strictTag (-41) (-39) 0, strictTag (-1) 1 0,
       strictTag 39 41 0, strictTag (-41) (-39) 0,
       -- N15: 1.101 printed at .001, doubled thousandths
       roundedTag 2201 2203 2200 100,
       -- N16: mean of 1.0 + 1.2, doubled tenths [21,23].
       roundedTag 21 23 22 1,
       -- N17: same printed cell at target quantum.
       roundedTag 21 23 22 1 true,
       -- N20: 2.3 vs 1.1.
       roundedTag 45 47 22 1]
