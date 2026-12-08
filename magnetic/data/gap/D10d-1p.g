# D10d-1p (D_10d1'): data/json/D10d-1p.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
o3m := rec(
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A1", "A2", "B1", "B2", "E1", "E2", "E3", "E4", "E5", "E6", "E7", "E8", "E9" ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "A1",
        ("b") := "A1",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "A2",
        ("couplings") := [
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "B1",
        ("couplings") := [
          rec(
            ("c") := "B1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/2/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "B2",
        ("couplings") := [
          rec(
            ("c") := "B2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/3/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E1",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E2",
        ("couplings") := [
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/5/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E3",
        ("couplings") := [
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/6/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E4",
        ("couplings") := [
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/7/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E5",
        ("couplings") := [
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/8/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E6",
        ("couplings") := [
          rec(
            ("c") := "E6",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/9/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E7",
        ("couplings") := [
          rec(
            ("c") := "E7",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/10/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E8",
        ("couplings") := [
          rec(
            ("c") := "E8",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/11/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E9",
        ("couplings") := [
          rec(
            ("c") := "E9",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/12/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "A2",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/13/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "B1",
        ("couplings") := [
          rec(
            ("c") := "B2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/14/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "B2",
        ("couplings") := [
          rec(
            ("c") := "B1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/15/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E1",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/16/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E2",
        ("couplings") := [
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/17/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E3",
        ("couplings") := [
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/18/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E4",
        ("couplings") := [
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/19/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E5",
        ("couplings") := [
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/20/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E6",
        ("couplings") := [
          rec(
            ("c") := "E6",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/21/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E7",
        ("couplings") := [
          rec(
            ("c") := "E7",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/22/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E8",
        ("couplings") := [
          rec(
            ("c") := "E8",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/23/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E9",
        ("couplings") := [
          rec(
            ("c") := "E9",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/24/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "B1",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/25/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "B2",
        ("couplings") := [
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/26/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E1",
        ("couplings") := [
          rec(
            ("c") := "E9",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/27/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E2",
        ("couplings") := [
          rec(
            ("c") := "E8",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/28/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E3",
        ("couplings") := [
          rec(
            ("c") := "E7",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/29/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E4",
        ("couplings") := [
          rec(
            ("c") := "E6",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/30/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E5",
        ("couplings") := [
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/31/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E6",
        ("couplings") := [
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/32/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E7",
        ("couplings") := [
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/33/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E8",
        ("couplings") := [
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/34/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E9",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/35/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "B2",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/36/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E1",
        ("couplings") := [
          rec(
            ("c") := "E9",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/37/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E2",
        ("couplings") := [
          rec(
            ("c") := "E8",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/38/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E3",
        ("couplings") := [
          rec(
            ("c") := "E7",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/39/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E4",
        ("couplings") := [
          rec(
            ("c") := "E6",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/40/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E5",
        ("couplings") := [
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/41/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E6",
        ("couplings") := [
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/42/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E7",
        ("couplings") := [
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/43/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E8",
        ("couplings") := [
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/44/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E9",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/45/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E1",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/46/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/46/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/46/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E2",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/47/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/47/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E3",
        ("couplings") := [
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/48/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/48/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E4",
        ("couplings") := [
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/49/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/49/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E5",
        ("couplings") := [
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/50/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E6",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/50/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E6",
        ("couplings") := [
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/51/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/51/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E7",
        ("couplings") := [
          rec(
            ("c") := "E6",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/52/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E8",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/52/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E8",
        ("couplings") := [
          rec(
            ("c") := "E7",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/53/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/53/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E9",
        ("couplings") := [
          rec(
            ("c") := "B1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/54/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "B2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/54/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E8",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/54/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E2",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/55/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/55/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/55/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E3",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/56/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/56/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E4",
        ("couplings") := [
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/57/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E6",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/57/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E5",
        ("couplings") := [
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/58/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/58/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E6",
        ("couplings") := [
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/59/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E8",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/59/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E7",
        ("couplings") := [
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/60/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/60/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E8",
        ("couplings") := [
          rec(
            ("c") := "B1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/61/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "B2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/61/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E6",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/61/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E9",
        ("couplings") := [
          rec(
            ("c") := "E7",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/62/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/62/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E3",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/63/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/63/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E6",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/63/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E4",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/64/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/64/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E5",
        ("couplings") := [
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/65/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E8",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/65/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E6",
        ("couplings") := [
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/66/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/66/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E7",
        ("couplings") := [
          rec(
            ("c") := "B1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/67/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "B2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/67/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/67/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E8",
        ("couplings") := [
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/68/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/68/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E9",
        ("couplings") := [
          rec(
            ("c") := "E6",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/69/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E8",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/69/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E4",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/70/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/70/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E8",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/70/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E5",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/71/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/71/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E6",
        ("couplings") := [
          rec(
            ("c") := "B1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/72/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "B2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/72/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/72/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E7",
        ("couplings") := [
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/73/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/73/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E8",
        ("couplings") := [
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/74/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E8",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/74/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E9",
        ("couplings") := [
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/75/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/75/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E5",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/76/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/76/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "B1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/76/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "B2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/76/couplings/3",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E6",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/77/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E9",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/77/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E7",
        ("couplings") := [
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/78/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E8",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/78/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E8",
        ("couplings") := [
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/79/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/79/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E9",
        ("couplings") := [
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/80/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E6",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/80/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E6",
        ("b") := "E6",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/81/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/81/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E8",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/81/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E6",
        ("b") := "E7",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/82/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E7",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/82/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E6",
        ("b") := "E8",
        ("couplings") := [
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/83/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E6",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/83/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E6",
        ("b") := "E9",
        ("couplings") := [
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/84/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/84/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7",
        ("b") := "E7",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/85/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/85/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E6",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/85/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7",
        ("b") := "E8",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/86/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E5",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/86/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E7",
        ("b") := "E9",
        ("couplings") := [
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/87/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/87/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E8",
        ("b") := "E8",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/88/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/88/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/88/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E8",
        ("b") := "E9",
        ("couplings") := [
          rec(
            ("c") := "E1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/89/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/89/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E9",
        ("b") := "E9",
        ("couplings") := [
          rec(
            ("c") := "A1",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/90/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/90/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D10d#/clebsch_gordan/products/90/couplings/2",
            ("separation") := "unique"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [
      [ 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1 ],
      [ 1, 1, 1, 1, 1, 1, -1, 1, 1, 1, 1, 1, -1 ],
      [ 1, 1, 1, 1, 1, 1, 1, -1, -1, -1, -1, -1, -1 ],
      [ 1, 1, 1, 1, 1, 1, -1, -1, -1, -1, -1, -1, 1 ],
      [
        2,
        -1*E(5)^2+-1*E(5)^3,
        -1+-1*E(5)^2+-1*E(5)^3,
        1+E(5)^2+E(5)^3,
        E(5)^2+E(5)^3,
        -2,
        0,
        2*E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7,
        E(20)^3+-1*E(20)^7,
        0,
        -1*E(20)^3+E(20)^7,
        -2*E(20)+E(20)^3+-1*E(20)^5+E(20)^7,
        0
      ],
      [
        2,
        -1+-1*E(5)^2+-1*E(5)^3,
        E(5)^2+E(5)^3,
        E(5)^2+E(5)^3,
        -1+-1*E(5)^2+-1*E(5)^3,
        2,
        0,
        -1*E(5)^2+-1*E(5)^3,
        1+E(5)^2+E(5)^3,
        -2,
        1+E(5)^2+E(5)^3,
        -1*E(5)^2+-1*E(5)^3,
        0
      ],
      [
        2,
        1+E(5)^2+E(5)^3,
        E(5)^2+E(5)^3,
        -1*E(5)^2+-1*E(5)^3,
        -1+-1*E(5)^2+-1*E(5)^3,
        -2,
        0,
        E(20)^3+-1*E(20)^7,
        -2*E(20)+E(20)^3+-1*E(20)^5+E(20)^7,
        0,
        2*E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7,
        -1*E(20)^3+E(20)^7,
        0
      ],
      [
        2,
        E(5)^2+E(5)^3,
        -1+-1*E(5)^2+-1*E(5)^3,
        -1+-1*E(5)^2+-1*E(5)^3,
        E(5)^2+E(5)^3,
        2,
        0,
        -1+-1*E(5)^2+-1*E(5)^3,
        E(5)^2+E(5)^3,
        2,
        E(5)^2+E(5)^3,
        -1+-1*E(5)^2+-1*E(5)^3,
        0
      ],
      [ 2, -2, 2, -2, 2, -2, 0, 0, 0, 0, 0, 0, 0 ],
      [
        2,
        E(5)^2+E(5)^3,
        -1+-1*E(5)^2+-1*E(5)^3,
        -1+-1*E(5)^2+-1*E(5)^3,
        E(5)^2+E(5)^3,
        2,
        0,
        1+E(5)^2+E(5)^3,
        -1*E(5)^2+-1*E(5)^3,
        -2,
        -1*E(5)^2+-1*E(5)^3,
        1+E(5)^2+E(5)^3,
        0
      ],
      [
        2,
        1+E(5)^2+E(5)^3,
        E(5)^2+E(5)^3,
        -1*E(5)^2+-1*E(5)^3,
        -1+-1*E(5)^2+-1*E(5)^3,
        -2,
        0,
        -1*E(20)^3+E(20)^7,
        2*E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7,
        0,
        -2*E(20)+E(20)^3+-1*E(20)^5+E(20)^7,
        E(20)^3+-1*E(20)^7,
        0
      ],
      [
        2,
        -1+-1*E(5)^2+-1*E(5)^3,
        E(5)^2+E(5)^3,
        E(5)^2+E(5)^3,
        -1+-1*E(5)^2+-1*E(5)^3,
        2,
        0,
        E(5)^2+E(5)^3,
        -1+-1*E(5)^2+-1*E(5)^3,
        2,
        -1+-1*E(5)^2+-1*E(5)^3,
        E(5)^2+E(5)^3,
        0
      ],
      [
        2,
        -1*E(5)^2+-1*E(5)^3,
        -1+-1*E(5)^2+-1*E(5)^3,
        1+E(5)^2+E(5)^3,
        E(5)^2+E(5)^3,
        -2,
        0,
        -2*E(20)+E(20)^3+-1*E(20)^5+E(20)^7,
        -1*E(20)^3+E(20)^7,
        0,
        E(20)^3+-1*E(20)^7,
        2*E(20)+-1*E(20)^3+E(20)^5+-1*E(20)^7,
        0
      ]
    ],
    ("classes") := [
      [ "E" ],
      [ "C10" ],
      [ "C5" ],
      [ "C103" ],
      [ "C52" ],
      [ "C2" ],
      [ "C2p" ],
      [ "S20" ],
      [ "S203" ],
      [ "S4" ],
      [ "S207" ],
      [ "S209" ],
      [ "sd" ]
    ],
    ("rows") := [
      [ "A1" ],
      [ "A2" ],
      [ "B1" ],
      [ "B2" ],
      [ "E1" ],
      [ "E2" ],
      [ "E3" ],
      [ "E4" ],
      [ "E5" ],
      [ "E6" ],
      [ "E7" ],
      [ "E8" ],
      [ "E9" ]
    ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := "rotation/D10d#/clebsch_gordan/products/0/couplings/0",
      ("case") := "a",
      ("irrep") := "A1"
    ),
    rec(
      ("N") := "rotation/D10d#/clebsch_gordan/products/13/couplings/0",
      ("case") := "a",
      ("irrep") := "A2"
    ),
    rec(
      ("N") := "rotation/D10d#/clebsch_gordan/products/25/couplings/0",
      ("case") := "a",
      ("irrep") := "B1"
    ),
    rec(
      ("N") := "rotation/D10d#/clebsch_gordan/products/36/couplings/0",
      ("case") := "a",
      ("irrep") := "B2"
    ),
    rec(
      ("N") := "rotation/D10d#/clebsch_gordan/products/46/couplings/0",
      ("case") := "a",
      ("irrep") := "E1"
    ),
    rec(
      ("N") := "rotation/D10d#/clebsch_gordan/products/55/couplings/0",
      ("case") := "a",
      ("irrep") := "E2"
    ),
    rec(
      ("N") := "rotation/D10d#/clebsch_gordan/products/63/couplings/0",
      ("case") := "a",
      ("irrep") := "E3"
    ),
    rec(
      ("N") := "rotation/D10d#/clebsch_gordan/products/70/couplings/0",
      ("case") := "a",
      ("irrep") := "E4"
    ),
    rec(
      ("N") := "rotation/D10d#/clebsch_gordan/products/76/couplings/0",
      ("case") := "a",
      ("irrep") := "E5"
    ),
    rec(
      ("N") := "rotation/D10d#/clebsch_gordan/products/81/couplings/0",
      ("case") := "a",
      ("irrep") := "E6"
    ),
    rec(
      ("N") := "rotation/D10d#/clebsch_gordan/products/85/couplings/0",
      ("case") := "a",
      ("irrep") := "E7"
    ),
    rec(
      ("N") := "rotation/D10d#/clebsch_gordan/products/88/couplings/0",
      ("case") := "a",
      ("irrep") := "E8"
    ),
    rec(
      ("N") := "rotation/D10d#/clebsch_gordan/products/90/couplings/0",
      ("case") := "a",
      ("irrep") := "E9"
    )
  ],
  ("fusion") := rec(
    ("corepresentations") := [ "A1", "A2", "B1", "B2", "E1", "E2", "E3", "E4", "E5", "E6", "E7", "E8", "E9" ],
    ("products") := [
      rec(
        ("a") := "A1",
        ("b") := "A1",
        ("terms") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "A2",
        ("terms") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "B1",
        ("terms") := [ rec( ("corepresentation") := "B1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "B2",
        ("terms") := [ rec( ("corepresentation") := "B2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E1",
        ("terms") := [ rec( ("corepresentation") := "E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E2",
        ("terms") := [ rec( ("corepresentation") := "E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E3",
        ("terms") := [ rec( ("corepresentation") := "E3", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E4",
        ("terms") := [ rec( ("corepresentation") := "E4", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E5",
        ("terms") := [ rec( ("corepresentation") := "E5", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E6",
        ("terms") := [ rec( ("corepresentation") := "E6", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E7",
        ("terms") := [ rec( ("corepresentation") := "E7", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E8",
        ("terms") := [ rec( ("corepresentation") := "E8", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1",
        ("b") := "E9",
        ("terms") := [ rec( ("corepresentation") := "E9", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "A2",
        ("terms") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "B1",
        ("terms") := [ rec( ("corepresentation") := "B2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "B2",
        ("terms") := [ rec( ("corepresentation") := "B1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E1",
        ("terms") := [ rec( ("corepresentation") := "E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E2",
        ("terms") := [ rec( ("corepresentation") := "E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E3",
        ("terms") := [ rec( ("corepresentation") := "E3", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E4",
        ("terms") := [ rec( ("corepresentation") := "E4", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E5",
        ("terms") := [ rec( ("corepresentation") := "E5", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E6",
        ("terms") := [ rec( ("corepresentation") := "E6", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E7",
        ("terms") := [ rec( ("corepresentation") := "E7", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E8",
        ("terms") := [ rec( ("corepresentation") := "E8", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2",
        ("b") := "E9",
        ("terms") := [ rec( ("corepresentation") := "E9", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "B1",
        ("terms") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "B2",
        ("terms") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E1",
        ("terms") := [ rec( ("corepresentation") := "E9", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E2",
        ("terms") := [ rec( ("corepresentation") := "E8", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E3",
        ("terms") := [ rec( ("corepresentation") := "E7", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E4",
        ("terms") := [ rec( ("corepresentation") := "E6", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E5",
        ("terms") := [ rec( ("corepresentation") := "E5", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E6",
        ("terms") := [ rec( ("corepresentation") := "E4", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E7",
        ("terms") := [ rec( ("corepresentation") := "E3", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E8",
        ("terms") := [ rec( ("corepresentation") := "E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B1",
        ("b") := "E9",
        ("terms") := [ rec( ("corepresentation") := "E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "B2",
        ("terms") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E1",
        ("terms") := [ rec( ("corepresentation") := "E9", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E2",
        ("terms") := [ rec( ("corepresentation") := "E8", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E3",
        ("terms") := [ rec( ("corepresentation") := "E7", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E4",
        ("terms") := [ rec( ("corepresentation") := "E6", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E5",
        ("terms") := [ rec( ("corepresentation") := "E5", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E6",
        ("terms") := [ rec( ("corepresentation") := "E4", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E7",
        ("terms") := [ rec( ("corepresentation") := "E3", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E8",
        ("terms") := [ rec( ("corepresentation") := "E2", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "B2",
        ("b") := "E9",
        ("terms") := [ rec( ("corepresentation") := "E1", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E1",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E2",
        ("terms") := [
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E3",
        ("terms") := [
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E4",
        ("terms") := [
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E5",
        ("terms") := [
          rec( ("corepresentation") := "E4", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E6", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E6",
        ("terms") := [
          rec( ("corepresentation") := "E5", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E7",
        ("terms") := [
          rec( ("corepresentation") := "E6", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E8", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E8",
        ("terms") := [
          rec( ("corepresentation") := "E7", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1",
        ("b") := "E9",
        ("terms") := [
          rec( ("corepresentation") := "B1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "B2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E8", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E2",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E3",
        ("terms") := [
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E4",
        ("terms") := [
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E6", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E5",
        ("terms") := [
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E6",
        ("terms") := [
          rec( ("corepresentation") := "E4", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E8", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E7",
        ("terms") := [
          rec( ("corepresentation") := "E5", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E8",
        ("terms") := [
          rec( ("corepresentation") := "B1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "B2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E6", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2",
        ("b") := "E9",
        ("terms") := [
          rec( ("corepresentation") := "E7", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E3",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E6", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E4",
        ("terms") := [
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E5",
        ("terms") := [
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E8", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E6",
        ("terms") := [
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E7",
        ("terms") := [
          rec( ("corepresentation") := "B1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "B2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E8",
        ("terms") := [
          rec( ("corepresentation") := "E5", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3",
        ("b") := "E9",
        ("terms") := [
          rec( ("corepresentation") := "E6", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E8", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E4",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E8", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E5",
        ("terms") := [
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E6",
        ("terms") := [
          rec( ("corepresentation") := "B1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "B2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E7",
        ("terms") := [
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E8",
        ("terms") := [
          rec( ("corepresentation") := "E4", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E8", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4",
        ("b") := "E9",
        ("terms") := [
          rec( ("corepresentation") := "E5", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E5",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "B1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "B2", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E6",
        ("terms") := [
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E9", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E7",
        ("terms") := [
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E8", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E8",
        ("terms") := [
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E5",
        ("b") := "E9",
        ("terms") := [
          rec( ("corepresentation") := "E4", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E6", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E6",
        ("b") := "E6",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E8", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E6",
        ("b") := "E7",
        ("terms") := [
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E7", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E6",
        ("b") := "E8",
        ("terms") := [
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E6", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E6",
        ("b") := "E9",
        ("terms") := [
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7",
        ("b") := "E7",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E6", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7",
        ("b") := "E8",
        ("terms") := [
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E5", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E7",
        ("b") := "E9",
        ("terms") := [
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E8",
        ("b") := "E8",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E8",
        ("b") := "E9",
        ("terms") := [
          rec( ("corepresentation") := "E1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E9",
        ("b") := "E9",
        ("terms") := [
          rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "rotation/D10d#",
    ("abstract_type") := "Z_2 x Dih(40)",
    ("alternative_names") := [ rec( ("source") := "ChenGuLiuWen2013", ("symbol") := "D_10d x Z_2^T" ) ],
    ("centralizer") := rec( ("normalizer_index") := 20, ("symbol") := "C_2h1'" ),
    ("gap_smallgroup_id") := [ 80, 37 ],
    ("hermann_mauguin") := "-202m1'",
    ("images") := rec(
      ("axial_even") := rec(
        ("record") := rec( ("reason") := "outside-the-catalogue", ("value") := fail ),
        ("symbol") := "D_20"
      ),
      ("axial_odd") := rec(
        ("record") := rec( ("reason") := "outside-the-catalogue", ("value") := fail ),
        ("symbol") := "D_20h"
      ),
      ("polar_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/D10d#"
      ),
      ("polar_odd") := rec(
        ("record") := rec( ("reason") := "outside-the-catalogue", ("value") := fail ),
        ("symbol") := "D_20h"
      )
    ),
    ("magnetic_type") := "II",
    ("normalizer") := rec( ("index") := 2, ("symbol") := "D_20h1'" ),
    ("preimage") := "magnetic-double/2D10d-1p#",
    ("symbol") := "D_10d1'",
    ("symmetry_number") := "rotation/D10d#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("bases") := "rotation/D10d#/subduction_basis",
    ("corepresentations") := [
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "A1",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "1" ) ], ("degree") := 1 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "A2",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "2" ) ], ("degree") := 2 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "B1",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "2" ) ], ("degree") := 2 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "B2",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "2" ) ], ("degree") := 2 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "E1",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [ rec( ("e") := 1, ("exponents") := "1,1" ) ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("e") := 1, ("exponents") := "20,0" ),
              rec( ("e") := 1, ("exponents") := "0,20" )
            ],
            ("degree") := 20
          )
        ],
        ("hilbert_series") := rec(
          ("denominator") := "rotation/D10d#/subduction_unitary/levels/0/symmetric/generating_function/denominator",
          ("numerator") := "rotation/D10d#/subduction_unitary/levels/0/symmetric/generating_function/numerators/0/coefficients"
        )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "E2",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [ rec( ("e") := 1, ("exponents") := "1,1" ) ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("e") := 1, ("exponents") := "10,0" ),
              rec( ("e") := 1, ("exponents") := "0,10" )
            ],
            ("degree") := 10
          )
        ],
        ("hilbert_series") := rec(
          ("denominator") := "rotation/D10d#/subduction_unitary/levels/1/symmetric/generating_function/denominator",
          ("numerator") := "rotation/D10d#/subduction_unitary/levels/1/symmetric/generating_function/numerators/0/coefficients"
        )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "E3",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [ rec( ("e") := 1, ("exponents") := "1,1" ) ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("e") := 1, ("exponents") := "20,0" ),
              rec( ("e") := 1, ("exponents") := "0,20" )
            ],
            ("degree") := 20
          )
        ],
        ("hilbert_series") := rec(
          ("denominator") := "rotation/D10d#/subduction_unitary/levels/2/symmetric/generating_function/denominator",
          ("numerator") := "rotation/D10d#/subduction_unitary/levels/2/symmetric/generating_function/numerators/0/coefficients"
        )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "E4",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [ rec( ("e") := 1, ("exponents") := "1,1" ) ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("e") := 1, ("exponents") := "5,0" ),
              rec( ("e") := 1, ("exponents") := "0,5" )
            ],
            ("degree") := 5
          )
        ],
        ("hilbert_series") := rec(
          ("denominator") := "rotation/D10d#/subduction_unitary/levels/3/symmetric/generating_function/denominator",
          ("numerator") := "rotation/D10d#/subduction_unitary/levels/3/symmetric/generating_function/numerators/0/coefficients"
        )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "E5",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [ rec( ("e") := 1, ("exponents") := "1,1" ) ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("e") := 1, ("exponents") := "4,0" ),
              rec( ("e") := 1, ("exponents") := "0,4" )
            ],
            ("degree") := 4
          )
        ],
        ("hilbert_series") := rec(
          ("denominator") := "rotation/D10d#/subduction_unitary/levels/4/symmetric/generating_function/denominator",
          ("numerator") := "rotation/D10d#/subduction_unitary/levels/4/symmetric/generating_function/numerators/0/coefficients"
        )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "E6",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [ rec( ("e") := 1, ("exponents") := "1,1" ) ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("e") := 1, ("exponents") := "10,0" ),
              rec( ("e") := 1, ("exponents") := "0,10" )
            ],
            ("degree") := 10
          )
        ],
        ("hilbert_series") := rec(
          ("denominator") := "rotation/D10d#/subduction_unitary/levels/5/symmetric/generating_function/denominator",
          ("numerator") := "rotation/D10d#/subduction_unitary/levels/5/symmetric/generating_function/numerators/0/coefficients"
        )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "E7",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [ rec( ("e") := 1, ("exponents") := "1,1" ) ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("e") := 1, ("exponents") := "20,0" ),
              rec( ("e") := 1, ("exponents") := "0,20" )
            ],
            ("degree") := 20
          )
        ],
        ("hilbert_series") := rec(
          ("denominator") := "rotation/D10d#/subduction_unitary/levels/6/symmetric/generating_function/denominator",
          ("numerator") := "rotation/D10d#/subduction_unitary/levels/6/symmetric/generating_function/numerators/0/coefficients"
        )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "E8",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [ rec( ("e") := 1, ("exponents") := "1,1" ) ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("exponents") := "5,0", ("q") := [ 1, 1 ] ),
              rec( ("exponents") := "0,5", ("q") := [ -1, 1 ] )
            ],
            ("degree") := 5,
            ("factor") := E(4)
          )
        ],
        ("hilbert_series") := rec(
          ("denominator") := "rotation/D10d#/subduction_unitary/levels/7/symmetric/generating_function/denominator",
          ("numerator") := "rotation/D10d#/subduction_unitary/levels/7/symmetric/generating_function/numerators/0/coefficients"
        )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "E9",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [ rec( ("e") := 1, ("exponents") := "1,1" ) ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("e") := 1, ("exponents") := "20,0" ),
              rec( ("e") := 1, ("exponents") := "0,20" )
            ],
            ("degree") := 20
          )
        ],
        ("hilbert_series") := rec(
          ("denominator") := "rotation/D10d#/subduction_unitary/levels/8/symmetric/generating_function/denominator",
          ("numerator") := "rotation/D10d#/subduction_unitary/levels/8/symmetric/generating_function/numerators/0/coefficients"
        )
      )
    ],
    ("multipoles") := [
      rec(
        ("J") := 0,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D10d#/subduction_o3/parities/g/table/0/A1"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D10d#/subduction_o3/parities/u/table/1/A1"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D10d#/subduction_o3/parities/g/table/2/A1"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D10d#/subduction_o3/parities/u/table/3/A1"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D10d#/subduction_o3/parities/g/table/4/A1"
      ),
      rec(
        ("J") := 0,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D10d#/subduction_o3/parities/u/table/0/A1"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D10d#/subduction_o3/parities/g/table/1/A1"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D10d#/subduction_o3/parities/u/table/2/A1"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D10d#/subduction_o3/parities/g/table/3/A1"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D10d#/subduction_o3/parities/u/table/4/A1"
      )
    ],
    ("rings") := rec(
      ("axial_even") := rec( ("reason") := "outside-the-catalogue", ("value") := fail ),
      ("axial_odd") := rec( ("reason") := "outside-the-catalogue", ("value") := fail ),
      ("polar_even") := "rotation/D10d#/invariants",
      ("polar_odd") := rec( ("reason") := "outside-the-catalogue", ("value") := fail )
    ),
    ("two_vectors") := rec(
      ("counts") := [
        rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 2, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 3, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 4, ("count") := 0 ),
        rec( ("a") := 1, ("b") := 5, ("count") := 0 ),
        rec( ("a") := 2, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 2, ("b") := 2, ("count") := 6 ),
        rec( ("a") := 2, ("b") := 3, ("count") := 0 ),
        rec( ("a") := 2, ("b") := 4, ("count") := 10 ),
        rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 3, ("b") := 2, ("count") := 0 ),
        rec( ("a") := 3, ("b") := 3, ("count") := 0 ),
        rec( ("a") := 4, ("b") := 1, ("count") := 0 ),
        rec( ("a") := 4, ("b") := 2, ("count") := 10 ),
        rec( ("a") := 5, ("b") := 1, ("count") := 0 )
      ],
      ("kinds") := [ "polar_even", "axial_odd" ],
      ("polynomials") := [
        rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
        rec( ("a") := 1, ("b") := 2, ("basis") := [] ),
        rec( ("a") := 1, ("b") := 3, ("basis") := [] ),
        rec( ("a") := 2, ("b") := 1, ("basis") := [] ),
        "rotation/D10d#/invariants/vector_pairs/1/polynomials/4",
        rec( ("a") := 3, ("b") := 1, ("basis") := [] )
      ]
    ),
    ("vector_pairs") := [
      rec(
        ("counts") := "rotation/D10d#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_even", "polar_even" ],
        ("polynomials") := "rotation/D10d#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 6 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 10 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 10 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 0 )
        ],
        ("kinds") := [ "polar_even", "polar_odd" ],
        ("polynomials") := [
          rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
          rec( ("a") := 1, ("b") := 2, ("basis") := [] ),
          rec( ("a") := 1, ("b") := 3, ("basis") := [] ),
          rec( ("a") := 2, ("b") := 1, ("basis") := [] ),
          "rotation/D10d#/invariants/vector_pairs/0/polynomials/4",
          rec( ("a") := 3, ("b") := 1, ("basis") := [] )
        ]
      ),
      rec(
        ("counts") := "rotation/D10d#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_even", "axial_even" ],
        ("polynomials") := "rotation/D10d#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/D10d#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_odd", "polar_odd" ],
        ("polynomials") := "rotation/D10d#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := "rotation/D10d#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_odd", "axial_even" ],
        ("polynomials") := "rotation/D10d#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 6 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 10 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 10 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 0 )
        ],
        ("kinds") := [ "polar_odd", "axial_odd" ],
        ("polynomials") := [
          rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
          rec( ("a") := 1, ("b") := 2, ("basis") := [] ),
          rec( ("a") := 1, ("b") := 3, ("basis") := [] ),
          rec( ("a") := 2, ("b") := 1, ("basis") := [] ),
          "rotation/D10d#/invariants/vector_pairs/1/polynomials/4",
          rec( ("a") := 3, ("b") := 1, ("basis") := [] )
        ]
      ),
      rec(
        ("counts") := "rotation/D10d#/invariants/vector_pairs/2/counts",
        ("kinds") := [ "axial_even", "axial_even" ],
        ("polynomials") := "rotation/D10d#/invariants/vector_pairs/2/polynomials"
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 1 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 2 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 6 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 10 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 3 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 0 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 10 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 0 )
        ],
        ("kinds") := [ "axial_even", "axial_odd" ],
        ("polynomials") := [
          rec( ("a") := 1, ("b") := 1, ("basis") := [] ),
          rec(
            ("a") := 1,
            ("b") := 2,
            ("basis") := [ rec( ("0,1,0;1,0,1") := -1, ("1,0,0;0,1,1") := 1 ) ]
          ),
          rec( ("a") := 1, ("b") := 3, ("basis") := [] ),
          rec( ("a") := 2, ("b") := 1, ("basis") := [] ),
          "rotation/D10d#/invariants/vector_pairs/2/polynomials/4",
          rec( ("a") := 3, ("b") := 1, ("basis") := [] )
        ]
      ),
      rec(
        ("counts") := "rotation/D10d#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "axial_odd", "axial_odd" ],
        ("polynomials") := "rotation/D10d#/invariants/vector_pairs/0/polynomials"
      )
    ]
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/D10d-1p.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "A1",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
          ("odd") := []
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "A2",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
          ("odd") := []
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "B1",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
          ("odd") := []
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "B2",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
          ("odd") := []
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E1",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E2", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("electric") := [ 2 ], ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 2, 0, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "E2",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E4", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 4, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E3",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E6", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 4, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "E4",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E8", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("electric-toroidal") := [ 2 ], ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E5",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "B1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "B2", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("electric") := [ 1 ], ("electric-toroidal") := [ 0, 2 ], ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "E6",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E8", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("electric-toroidal") := [ 2 ], ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 1, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E7",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E6", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 4, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "E8",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E4", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 4, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := true,
        ("level") := "E9",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E2", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("electric") := [ 2 ], ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 2, 0, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("dimension") := 3,
        ("kramers") := false,
        ("level") := "D(1)",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "E2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E9", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "A2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E9", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 3,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 2 ],
            ("electric-toroidal") := [ 1 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 2, 0, 4, 0, 4 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 2, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 2, 0, 2, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 1, 0, 1 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 2, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 3, 0, 1, 0, 0, 0, 0, 1, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 1, 0, 1, 0, 0, 0, 0, 1, 0, 3, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 2 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2 ]
          )
        )
      ),
      rec(
        ("dimension") := 5,
        ("kramers") := false,
        ("level") := "D(2)",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1", ("multiplicity") := 3 ),
            rec( ("corepresentation") := "E2", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "E4", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E7", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E9", ("multiplicity") := 2 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "A2", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "E2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E7", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E9", ("multiplicity") := 2 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 0, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 6,
          ("splits_first_order") := rec(
            ("electric") := [ 0, 2 ],
            ("electric-toroidal") := [ 1 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 2 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 3, 0, 7, 0, 9 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 2, 0, 5, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 4, 0, 6, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 3, 0, 4 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 3, 0, 4, 0, 2, 0, 0, 2, 0, 4, 0, 5, 0, 3, 0, 1, 1, 0, 3, 0, 2 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 2, 0, 3, 0, 1, 1, 0, 3, 0, 5, 0, 4, 0, 2, 0, 0, 2, 0, 4, 0, 3 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 4, 0, 2, 0, 0, 0, 0, 2, 0, 4, 0, 3, 0, 1, 0, 0, 1, 0, 3 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 20 ],
            ("numerator") := [ 0, 0, 3, 0, 1, 0, 0, 1, 0, 3, 0, 4, 0, 2, 0, 0, 0, 0, 2, 0, 4 ]
          )
        )
      )
    ]
  ),
  ("permutation_representations") := "rotation/D10d#/permutation_representations",
  ("schema") := "point-group-atlas/magnetic/group/1",
  ("subduction_corepresentations") := rec(
    ("J_max") := 6,
    ("g") := [
      rec(
        ("A1") := 1,
        ("A2") := 0,
        ("B1") := 0,
        ("B2") := 0,
        ("E1") := 0,
        ("E2") := 0,
        ("E3") := 0,
        ("E4") := 0,
        ("E5") := 0,
        ("E6") := 0,
        ("E7") := 0,
        ("E8") := 0,
        ("E9") := 0
      ),
      rec(
        ("A1") := 0,
        ("A2") := 1,
        ("B1") := 0,
        ("B2") := 0,
        ("E1") := 0,
        ("E2") := 0,
        ("E3") := 0,
        ("E4") := 0,
        ("E5") := 0,
        ("E6") := 0,
        ("E7") := 0,
        ("E8") := 0,
        ("E9") := 1
      ),
      rec(
        ("A1") := 1,
        ("A2") := 0,
        ("B1") := 0,
        ("B2") := 0,
        ("E1") := 0,
        ("E2") := 1,
        ("E3") := 0,
        ("E4") := 0,
        ("E5") := 0,
        ("E6") := 0,
        ("E7") := 0,
        ("E8") := 0,
        ("E9") := 1
      ),
      rec(
        ("A1") := 0,
        ("A2") := 1,
        ("B1") := 0,
        ("B2") := 0,
        ("E1") := 0,
        ("E2") := 1,
        ("E3") := 0,
        ("E4") := 0,
        ("E5") := 0,
        ("E6") := 0,
        ("E7") := 1,
        ("E8") := 0,
        ("E9") := 1
      ),
      rec(
        ("A1") := 1,
        ("A2") := 0,
        ("B1") := 0,
        ("B2") := 0,
        ("E1") := 0,
        ("E2") := 1,
        ("E3") := 0,
        ("E4") := 1,
        ("E5") := 0,
        ("E6") := 0,
        ("E7") := 1,
        ("E8") := 0,
        ("E9") := 1
      ),
      rec(
        ("A1") := 0,
        ("A2") := 1,
        ("B1") := 0,
        ("B2") := 0,
        ("E1") := 0,
        ("E2") := 1,
        ("E3") := 0,
        ("E4") := 1,
        ("E5") := 1,
        ("E6") := 0,
        ("E7") := 1,
        ("E8") := 0,
        ("E9") := 1
      ),
      rec(
        ("A1") := 1,
        ("A2") := 0,
        ("B1") := 0,
        ("B2") := 0,
        ("E1") := 0,
        ("E2") := 1,
        ("E3") := 0,
        ("E4") := 1,
        ("E5") := 1,
        ("E6") := 1,
        ("E7") := 1,
        ("E8") := 0,
        ("E9") := 1
      )
    ],
    ("u") := [
      rec(
        ("A1") := 0,
        ("A2") := 0,
        ("B1") := 1,
        ("B2") := 0,
        ("E1") := 0,
        ("E2") := 0,
        ("E3") := 0,
        ("E4") := 0,
        ("E5") := 0,
        ("E6") := 0,
        ("E7") := 0,
        ("E8") := 0,
        ("E9") := 0
      ),
      rec(
        ("A1") := 0,
        ("A2") := 0,
        ("B1") := 0,
        ("B2") := 1,
        ("E1") := 1,
        ("E2") := 0,
        ("E3") := 0,
        ("E4") := 0,
        ("E5") := 0,
        ("E6") := 0,
        ("E7") := 0,
        ("E8") := 0,
        ("E9") := 0
      ),
      rec(
        ("A1") := 0,
        ("A2") := 0,
        ("B1") := 1,
        ("B2") := 0,
        ("E1") := 1,
        ("E2") := 0,
        ("E3") := 0,
        ("E4") := 0,
        ("E5") := 0,
        ("E6") := 0,
        ("E7") := 0,
        ("E8") := 1,
        ("E9") := 0
      ),
      rec(
        ("A1") := 0,
        ("A2") := 0,
        ("B1") := 0,
        ("B2") := 1,
        ("E1") := 1,
        ("E2") := 0,
        ("E3") := 1,
        ("E4") := 0,
        ("E5") := 0,
        ("E6") := 0,
        ("E7") := 0,
        ("E8") := 1,
        ("E9") := 0
      ),
      rec(
        ("A1") := 0,
        ("A2") := 0,
        ("B1") := 1,
        ("B2") := 0,
        ("E1") := 1,
        ("E2") := 0,
        ("E3") := 1,
        ("E4") := 0,
        ("E5") := 0,
        ("E6") := 1,
        ("E7") := 0,
        ("E8") := 1,
        ("E9") := 0
      ),
      rec(
        ("A1") := 0,
        ("A2") := 0,
        ("B1") := 0,
        ("B2") := 1,
        ("E1") := 1,
        ("E2") := 0,
        ("E3") := 1,
        ("E4") := 0,
        ("E5") := 1,
        ("E6") := 1,
        ("E7") := 0,
        ("E8") := 1,
        ("E9") := 0
      ),
      rec(
        ("A1") := 0,
        ("A2") := 0,
        ("B1") := 1,
        ("B2") := 0,
        ("E1") := 1,
        ("E2") := 0,
        ("E3") := 1,
        ("E4") := 1,
        ("E5") := 1,
        ("E6") := 1,
        ("E7") := 0,
        ("E8") := 1,
        ("E9") := 0
      )
    ]
  ),
  ("subduction_o3") := "rotation/D10d#/subduction_o3",
  ("subgroup_lattice") := rec(
    ("nodes") := [
      rec(
        ("centralizer") := "n53",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 1,
        ("record") := "rotation/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n53",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 2,
        ("record") := "rotation/C2#",
        ("symbol") := "C_2"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 10,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := false,
        ("normalizer") := "n21",
        ("order") := 2,
        ("record") := "rotation/C2#",
        ("symbol") := "C_2"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 10,
        ("covers") := [ "n00" ],
        ("id") := "n03",
        ("magnetic_type") := "I",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n23",
        ("order") := 2,
        ("record") := "rotation/C1v#",
        ("symbol") := "C_1v"
      ),
      rec(
        ("centralizer") := "n53",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n04",
        ("magnetic_type") := "II",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 2,
        ("record") := "magnetic/C1-1p#",
        ("symbol") := "C_11'"
      ),
      rec(
        ("centralizer") := "n53",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n05",
        ("magnetic_type") := "III",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 2,
        ("record") := "magnetic/C2-C1#",
        ("symbol") := "C_2(C_1)",
        ("unitary") := rec( ("member") := 0, ("node") := "n00" )
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 10,
        ("covers") := [ "n00" ],
        ("id") := "n06",
        ("magnetic_type") := "III",
        ("node") := "n02",
        ("normal") := false,
        ("normalizer") := "n21",
        ("order") := 2,
        ("record") := "magnetic/C2-C1#",
        ("symbol") := "C_2(C_1)",
        ("unitary") := rec( ("member") := 0, ("node") := "n00" )
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 10,
        ("covers") := [ "n00" ],
        ("id") := "n07",
        ("magnetic_type") := "III",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n23",
        ("order") := 2,
        ("record") := "magnetic/C1v-C1#",
        ("symbol") := "C_1v(C_1)",
        ("unitary") := rec( ("member") := 0, ("node") := "n00" )
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 5,
        ("covers") := [ "n01", "n02" ],
        ("id") := "n08",
        ("magnetic_type") := "I",
        ("node") := "n04",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 4,
        ("record") := "rotation/D2#",
        ("symbol") := "D_2"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n09",
        ("magnetic_type") := "I",
        ("node") := "n05",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 4,
        ("record") := "rotation/S4#",
        ("symbol") := "S_4"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 5,
        ("covers") := [ "n01", "n03" ],
        ("id") := "n10",
        ("magnetic_type") := "I",
        ("node") := "n06",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 4,
        ("record") := "rotation/C2v#",
        ("symbol") := "C_2v"
      ),
      rec(
        ("centralizer") := "n53",
        ("class_size") := 1,
        ("covers") := [ "n01", "n04", "n05" ],
        ("id") := "n11",
        ("magnetic_type") := "II",
        ("node") := "n01",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 4,
        ("record") := "magnetic/C2-1p#",
        ("symbol") := "C_21'"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 10,
        ("covers") := [ "n02", "n04", "n06" ],
        ("id") := "n12",
        ("magnetic_type") := "II",
        ("node") := "n02",
        ("normal") := false,
        ("normalizer") := "n21",
        ("order") := 4,
        ("record") := "magnetic/C2-1p#",
        ("symbol") := "C_21'"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 10,
        ("covers") := [ "n03", "n04", "n07" ],
        ("id") := "n13",
        ("magnetic_type") := "II",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n23",
        ("order") := 4,
        ("record") := "magnetic/C1v-1p#",
        ("symbol") := "C_1v1'"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 5,
        ("covers") := [ "n01", "n06" ],
        ("id") := "n14",
        ("magnetic_type") := "III",
        ("node") := "n04",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 4,
        ("record") := "magnetic/D2-C2#",
        ("symbol") := "D_2(C_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n01" )
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 10,
        ("covers") := [ "n02", "n05", "n06" ],
        ("id") := "n15",
        ("magnetic_type") := "III",
        ("node") := "n04",
        ("normal") := false,
        ("normalizer") := "n21",
        ("order") := 4,
        ("record") := "magnetic/D2-C2#",
        ("symbol") := "D_2(C_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n02" )
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n01" ],
        ("id") := "n16",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 4,
        ("record") := "magnetic/S4-C2#",
        ("symbol") := "S_4(C_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n01" )
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 5,
        ("covers") := [ "n01", "n07" ],
        ("id") := "n17",
        ("magnetic_type") := "III",
        ("node") := "n06",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 4,
        ("record") := "magnetic/C2v-C2#",
        ("symbol") := "C_2v(C_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n01" )
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 10,
        ("covers") := [ "n03", "n05", "n07" ],
        ("id") := "n18",
        ("magnetic_type") := "III",
        ("node") := "n06",
        ("normal") := false,
        ("normalizer") := "n23",
        ("order") := 4,
        ("record") := "magnetic/C2v-C1v#",
        ("symbol") := "C_2v(C_1v)",
        ("unitary") := rec( ("member") := 0, ("node") := "n03" )
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n19",
        ("magnetic_type") := "I",
        ("node") := "n07",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 5,
        ("record") := "rotation/C5#",
        ("symbol") := "C_5"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 5,
        ("covers") := [ "n08", "n09", "n10" ],
        ("id") := "n20",
        ("magnetic_type") := "I",
        ("node") := "n08",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 8,
        ("record") := "rotation/D2d#",
        ("symbol") := "D_2d"
      ),
      rec(
        ("centralizer") := "n21",
        ("class_size") := 5,
        ("covers") := [ "n08", "n11", "n12", "n14", "n15" ],
        ("id") := "n21",
        ("magnetic_type") := "II",
        ("node") := "n04",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 8,
        ("record") := "magnetic/D2-1p#",
        ("symbol") := "D_21'"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n09", "n11", "n16" ],
        ("id") := "n22",
        ("magnetic_type") := "II",
        ("node") := "n05",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 8,
        ("record") := "magnetic/S4-1p#",
        ("symbol") := "S_41'"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 5,
        ("covers") := [ "n10", "n11", "n13", "n17", "n18" ],
        ("id") := "n23",
        ("magnetic_type") := "II",
        ("node") := "n06",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 8,
        ("record") := "magnetic/C2v-1p#",
        ("symbol") := "C_2v1'"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 5,
        ("covers") := [ "n08", "n16", "n17" ],
        ("id") := "n24",
        ("magnetic_type") := "III",
        ("node") := "n08",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 8,
        ("record") := "magnetic/D2d-D2#",
        ("symbol") := "D_2d(D_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n04" )
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 5,
        ("covers") := [ "n09", "n14", "n17" ],
        ("id") := "n25",
        ("magnetic_type") := "III",
        ("node") := "n08",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 8,
        ("record") := "magnetic/D2d-S4#",
        ("symbol") := "D_2d(S_4)",
        ("unitary") := rec( ("member") := 0, ("node") := "n05" )
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 5,
        ("covers") := [ "n10", "n14", "n16" ],
        ("id") := "n26",
        ("magnetic_type") := "III",
        ("node") := "n08",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 8,
        ("record") := "magnetic/D2d-C2v#",
        ("symbol") := "D_2d(C_2v)",
        ("unitary") := rec( ("member") := 2, ("node") := "n06" )
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n01", "n19" ],
        ("id") := "n27",
        ("magnetic_type") := "I",
        ("node") := "n09",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 10,
        ("record") := "rotation/C10#",
        ("symbol") := "C_10"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 2,
        ("covers") := [ "n02", "n19" ],
        ("id") := "n28",
        ("magnetic_type") := "I",
        ("node") := "n10",
        ("normal") := false,
        ("normalizer") := "n47",
        ("order") := 10,
        ("record") := "rotation/D5#",
        ("symbol") := "D_5"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 2,
        ("covers") := [ "n03", "n19" ],
        ("id") := "n29",
        ("magnetic_type") := "I",
        ("node") := "n11",
        ("normal") := false,
        ("normalizer") := "n49",
        ("order") := 10,
        ("record") := "rotation/C5v#",
        ("symbol") := "C_5v"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n04", "n19" ],
        ("id") := "n30",
        ("magnetic_type") := "II",
        ("node") := "n07",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 10,
        ("record") := "magnetic/C5-1p#",
        ("symbol") := "C_51'"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n05", "n19" ],
        ("id") := "n31",
        ("magnetic_type") := "III",
        ("node") := "n09",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 10,
        ("record") := "magnetic/C10-C5#",
        ("symbol") := "C_10(C_5)",
        ("unitary") := rec( ("member") := 0, ("node") := "n07" )
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 2,
        ("covers") := [ "n06", "n19" ],
        ("id") := "n32",
        ("magnetic_type") := "III",
        ("node") := "n10",
        ("normal") := false,
        ("normalizer") := "n47",
        ("order") := 10,
        ("record") := "magnetic/D5-C5#",
        ("symbol") := "D_5(C_5)",
        ("unitary") := rec( ("member") := 0, ("node") := "n07" )
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 2,
        ("covers") := [ "n07", "n19" ],
        ("id") := "n33",
        ("magnetic_type") := "III",
        ("node") := "n11",
        ("normal") := false,
        ("normalizer") := "n49",
        ("order") := 10,
        ("record") := "magnetic/C5v-C5#",
        ("symbol") := "C_5v(C_5)",
        ("unitary") := rec( ("member") := 0, ("node") := "n07" )
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 5,
        ("covers") := [ "n20", "n21", "n22", "n23", "n24", "n25", "n26" ],
        ("id") := "n34",
        ("magnetic_type") := "II",
        ("node") := "n08",
        ("normal") := false,
        ("normalizer") := "n34",
        ("order") := 16,
        ("record") := "magnetic/D2d-1p#",
        ("symbol") := "D_2d1'"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 1,
        ("covers") := [ "n08", "n27", "n28" ],
        ("id") := "n35",
        ("magnetic_type") := "I",
        ("node") := "n12",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 20,
        ("record") := "rotation/D10#",
        ("symbol") := "D_10"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n09", "n27" ],
        ("id") := "n36",
        ("magnetic_type") := "I",
        ("node") := "n13",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 20,
        ("record") := "rotation/S20#",
        ("symbol") := "S_20"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 1,
        ("covers") := [ "n10", "n27", "n29" ],
        ("id") := "n37",
        ("magnetic_type") := "I",
        ("node") := "n14",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 20,
        ("record") := "rotation/C10v#",
        ("symbol") := "C_10v"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n11", "n27", "n30", "n31" ],
        ("id") := "n38",
        ("magnetic_type") := "II",
        ("node") := "n09",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 20,
        ("record") := "magnetic/C10-1p#",
        ("symbol") := "C_101'"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 2,
        ("covers") := [ "n12", "n28", "n30", "n32" ],
        ("id") := "n39",
        ("magnetic_type") := "II",
        ("node") := "n10",
        ("normal") := false,
        ("normalizer") := "n47",
        ("order") := 20,
        ("record") := "magnetic/D5-1p#",
        ("symbol") := "D_51'"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 2,
        ("covers") := [ "n13", "n29", "n30", "n33" ],
        ("id") := "n40",
        ("magnetic_type") := "II",
        ("node") := "n11",
        ("normal") := false,
        ("normalizer") := "n49",
        ("order") := 20,
        ("record") := "magnetic/C5v-1p#",
        ("symbol") := "C_5v1'"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 1,
        ("covers") := [ "n14", "n27", "n32" ],
        ("id") := "n41",
        ("magnetic_type") := "III",
        ("node") := "n12",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 20,
        ("record") := "magnetic/D10-C10#",
        ("symbol") := "D_10(C_10)",
        ("unitary") := rec( ("member") := 0, ("node") := "n09" )
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 2,
        ("covers") := [ "n15", "n28", "n31", "n32" ],
        ("id") := "n42",
        ("magnetic_type") := "III",
        ("node") := "n12",
        ("normal") := false,
        ("normalizer") := "n47",
        ("order") := 20,
        ("record") := "magnetic/D10-D5#",
        ("symbol") := "D_10(D_5)",
        ("unitary") := rec( ("member") := 0, ("node") := "n10" )
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n16", "n27" ],
        ("id") := "n43",
        ("magnetic_type") := "III",
        ("node") := "n13",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 20,
        ("record") := "magnetic/S20-C10#",
        ("symbol") := "S_20(C_10)",
        ("unitary") := rec( ("member") := 0, ("node") := "n09" )
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 1,
        ("covers") := [ "n17", "n27", "n33" ],
        ("id") := "n44",
        ("magnetic_type") := "III",
        ("node") := "n14",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 20,
        ("record") := "magnetic/C10v-C10#",
        ("symbol") := "C_10v(C_10)",
        ("unitary") := rec( ("member") := 0, ("node") := "n09" )
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 2,
        ("covers") := [ "n18", "n29", "n31", "n33" ],
        ("id") := "n45",
        ("magnetic_type") := "III",
        ("node") := "n14",
        ("normal") := false,
        ("normalizer") := "n49",
        ("order") := 20,
        ("record") := "magnetic/C10v-C5v#",
        ("symbol") := "C_10v(C_5v)",
        ("unitary") := rec( ("member") := 0, ("node") := "n11" )
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 1,
        ("covers") := [ "n20", "n35", "n36", "n37" ],
        ("id") := "n46",
        ("magnetic_type") := "I",
        ("node") := "n15",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 40,
        ("record") := "rotation/D10d#",
        ("symbol") := "D_10d"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 1,
        ("covers") := [ "n21", "n35", "n38", "n39", "n41", "n42" ],
        ("id") := "n47",
        ("magnetic_type") := "II",
        ("node") := "n12",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 40,
        ("record") := "magnetic/D10-1p#",
        ("symbol") := "D_101'"
      ),
      rec(
        ("centralizer") := "n48",
        ("class_size") := 1,
        ("covers") := [ "n22", "n36", "n38", "n43" ],
        ("id") := "n48",
        ("magnetic_type") := "II",
        ("node") := "n13",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 40,
        ("record") := "magnetic/S20-1p#",
        ("symbol") := "S_201'"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 1,
        ("covers") := [ "n23", "n37", "n38", "n40", "n44", "n45" ],
        ("id") := "n49",
        ("magnetic_type") := "II",
        ("node") := "n14",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 40,
        ("record") := "magnetic/C10v-1p#",
        ("symbol") := "C_10v1'"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 1,
        ("covers") := [ "n24", "n35", "n43", "n44" ],
        ("id") := "n50",
        ("magnetic_type") := "III",
        ("node") := "n15",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 40,
        ("record") := "magnetic/D10d-D10#",
        ("symbol") := "D_10d(D_10)",
        ("unitary") := rec( ("member") := 0, ("node") := "n12" )
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 1,
        ("covers") := [ "n25", "n36", "n41", "n44" ],
        ("id") := "n51",
        ("magnetic_type") := "III",
        ("node") := "n15",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 40,
        ("record") := "magnetic/D10d-S20#",
        ("symbol") := "D_10d(S_20)",
        ("unitary") := rec( ("member") := 0, ("node") := "n13" )
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 1,
        ("covers") := [ "n26", "n37", "n41", "n43" ],
        ("id") := "n52",
        ("magnetic_type") := "III",
        ("node") := "n15",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 40,
        ("record") := "magnetic/D10d-C10v#",
        ("symbol") := "D_10d(C_10v)",
        ("unitary") := rec( ("member") := 0, ("node") := "n14" )
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 1,
        ("covers") := [ "n34", "n46", "n47", "n48", "n49", "n50", "n51", "n52" ],
        ("id") := "n53",
        ("magnetic_type") := "II",
        ("node") := "n15",
        ("normal") := true,
        ("normalizer") := "n53",
        ("order") := 80,
        ("record") := "magnetic/D10d-1p#",
        ("symbol") := "D_10d1'"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "A1",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "A2",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "B1",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "B1", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "B2",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "B2", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A1", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E1",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E3", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E2", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E2",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E6", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E4", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E3",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E3", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E9", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E6", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E4",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E4", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E8", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E8", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E5",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "E5", ("multiplicity") := 2 ) ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "B1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "B2", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E6",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E2", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E6", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E8", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E7",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E7", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E6", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E8",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E4", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E8", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E4", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A2", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E9",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E7", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E9", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E2", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "rotation/D10d#/character_table/irreps",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 0, ("1,3") := 4, ("2,1") := 0, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "A1",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 20 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 20 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 0, ("1,3") := 4, ("2,1") := 0, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "A2",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 20 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 20 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 0, ("1,3") := 4, ("2,1") := 0, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "B1",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 20 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 20 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 0, ("1,3") := 4, ("2,1") := 0, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "B2",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec( ("denominator") := [ 2, 2, 20 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 20 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 11, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 3, ("1,3") := 8, ("2,1") := 3, ("2,2") := 11, ("3,1") := 8 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 11, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 11, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E1",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 7, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 5, ("2,1") := 3, ("2,2") := 7, ("3,1") := 5 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 7, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 7, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E2",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 1, ("2,1") := 3, ("2,2") := 6, ("3,1") := 1 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E3",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 2, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 2, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E4",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 4, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 6, ("2,1") := 3, ("2,2") := 6, ("3,1") := 6 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 4, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E5",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 2 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 2, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 2, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E6",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 6, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 1, ("2,1") := 3, ("2,2") := 6, ("3,1") := 1 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E7",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 7, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 5, ("2,1") := 3, ("2,2") := 7, ("3,1") := 5 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 7, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 7, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E8",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 11, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 3, ("1,3") := 8, ("2,1") := 3, ("2,2") := 11, ("3,1") := 8 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 11, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 11, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E9",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 7, ("1,3") := 0, ("2,1") := 0, ("2,2") := 23, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 7, ("1,3") := 17, ("2,1") := 7, ("2,2") := 23, ("3,1") := 17 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 7, ("2,2") := 23, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 0, ("1,3") := 7, ("2,1") := 0, ("2,2") := 23, ("3,1") := 7 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(1)",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 2, 1, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 1, 2 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 2, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 3, 0, 1, 0, 0, 0, 0, 1, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 2, 0, 2, 0, 0, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 0, 0, 1, 0, 1 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 17, ("1,3") := 0, ("2,1") := 0, ("2,2") := 43, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 12,
            ("1,2") := 17,
            ("1,3") := 33,
            ("2,1") := 17,
            ("2,2") := 43,
            ("3,1") := 33
          ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 17, ("2,2") := 43, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 7, ("1,2") := 0, ("1,3") := 20, ("2,1") := 0, ("2,2") := 43, ("3,1") := 20 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "D(2)",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 3, 2, 4, 3, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 3, 4, 2, 3 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 3, 4, 4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 3, 3, 2 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 3, 0, 4, 0, 2, 0, 0, 2, 0, 4, 0, 5, 0, 3, 0, 1, 1, 0, 3, 0, 2 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 20 ],
          ("numerator") := [ 3, 0, 4, 0, 2, 0, 0, 1, 0, 3, 0, 4, 0, 2, 0, 0, 1, 0, 3, 0, 2 ]
        )
      )
    )
  ]
);
