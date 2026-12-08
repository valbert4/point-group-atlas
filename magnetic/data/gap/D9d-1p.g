# D9d-1p (D_9d1'): data/json/D9d-1p.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
o3m := rec(
  ("clebsch_gordan") := rec(
    ("corepresentations") := [ "A1g", "A2g", "E1g", "E2g", "E3g", "E4g", "A1u", "A2u", "E1u", "E2u", "E3u", "E4u" ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "A1g",
        ("b") := "A1g",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "A2g",
        ("couplings") := [
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E1g",
        ("couplings") := [
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/2/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E2g",
        ("couplings") := [
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/3/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E3g",
        ("couplings") := [
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E4g",
        ("couplings") := [
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/5/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "A1u",
        ("couplings") := [
          rec(
            ("c") := "A1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/6/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "A2u",
        ("couplings") := [
          rec(
            ("c") := "A2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/7/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E1u",
        ("couplings") := [
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/8/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E2u",
        ("couplings") := [
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/9/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E3u",
        ("couplings") := [
          rec(
            ("c") := "E3u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/10/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E4u",
        ("couplings") := [
          rec(
            ("c") := "E4u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/11/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "A2g",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/12/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E1g",
        ("couplings") := [
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/13/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E2g",
        ("couplings") := [
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/14/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E3g",
        ("couplings") := [
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/15/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E4g",
        ("couplings") := [
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/16/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "A1u",
        ("couplings") := [
          rec(
            ("c") := "A2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/17/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "A2u",
        ("couplings") := [
          rec(
            ("c") := "A1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/18/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E1u",
        ("couplings") := [
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/19/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E2u",
        ("couplings") := [
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/20/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E3u",
        ("couplings") := [
          rec(
            ("c") := "E3u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/21/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E4u",
        ("couplings") := [
          rec(
            ("c") := "E4u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/22/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E1g",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/23/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/23/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/23/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E2g",
        ("couplings") := [
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/24/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/24/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E3g",
        ("couplings") := [
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/25/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/25/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E4g",
        ("couplings") := [
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/26/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/26/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "A1u",
        ("couplings") := [
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/27/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "A2u",
        ("couplings") := [
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/28/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E1u",
        ("couplings") := [
          rec(
            ("c") := "A1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/29/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/29/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/29/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E2u",
        ("couplings") := [
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/30/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/30/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E3u",
        ("couplings") := [
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/31/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/31/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E4u",
        ("couplings") := [
          rec(
            ("c") := "E3u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/32/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/32/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E2g",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/33/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/33/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/33/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E3g",
        ("couplings") := [
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/34/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/34/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E4g",
        ("couplings") := [
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/35/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/35/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "A1u",
        ("couplings") := [
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/36/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "A2u",
        ("couplings") := [
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/37/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E1u",
        ("couplings") := [
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/38/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/38/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E2u",
        ("couplings") := [
          rec(
            ("c") := "A1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/39/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/39/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/39/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E3u",
        ("couplings") := [
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/40/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/40/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E4u",
        ("couplings") := [
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/41/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/41/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E3g",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/42/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/42/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/42/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E4g",
        ("couplings") := [
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/43/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/43/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "A1u",
        ("couplings") := [
          rec(
            ("c") := "E3u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/44/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "A2u",
        ("couplings") := [
          rec(
            ("c") := "E3u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/45/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E1u",
        ("couplings") := [
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/46/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/46/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E2u",
        ("couplings") := [
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/47/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/47/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E3u",
        ("couplings") := [
          rec(
            ("c") := "A1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/48/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/48/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/48/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E4u",
        ("couplings") := [
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/49/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/49/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E4g",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/50/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/50/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/50/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "A1u",
        ("couplings") := [
          rec(
            ("c") := "E4u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/51/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "A2u",
        ("couplings") := [
          rec(
            ("c") := "E4u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/52/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E1u",
        ("couplings") := [
          rec(
            ("c") := "E3u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/53/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/53/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E2u",
        ("couplings") := [
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/54/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/54/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E3u",
        ("couplings") := [
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/55/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/55/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E4u",
        ("couplings") := [
          rec(
            ("c") := "A1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/56/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2u",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/56/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1u",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/56/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "A1u",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/57/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "A2u",
        ("couplings") := [
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/58/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E1u",
        ("couplings") := [
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/59/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E2u",
        ("couplings") := [
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/60/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E3u",
        ("couplings") := [
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/61/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E4u",
        ("couplings") := [
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/62/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "A2u",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/63/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E1u",
        ("couplings") := [
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/64/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E2u",
        ("couplings") := [
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/65/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E3u",
        ("couplings") := [
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/66/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E4u",
        ("couplings") := [
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/67/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E1u",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/68/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/68/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/68/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E2u",
        ("couplings") := [
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/69/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/69/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E3u",
        ("couplings") := [
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/70/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/70/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E4u",
        ("couplings") := [
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/71/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/71/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E2u",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/72/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/72/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/72/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E3u",
        ("couplings") := [
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/73/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E4g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/73/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E4u",
        ("couplings") := [
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/74/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/74/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E3u",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/75/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/75/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E3g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/75/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E4u",
        ("couplings") := [
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/76/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/76/couplings/1",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E4u",
        ("couplings") := [
          rec(
            ("c") := "A1g",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/77/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "A2g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/77/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "E1g",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/D9d#/clebsch_gordan/products/77/couplings/2",
            ("separation") := "unique"
          )
        ]
      )
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [
      [ 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1 ],
      [ 1, 1, 1, 1, 1, -1, 1, 1, 1, 1, 1, -1 ],
      [
        2,
        E(9)+-1*E(9)^2+-1*E(9)^5,
        -1*E(9)+E(9)^2+-1*E(9)^4,
        -1,
        E(9)^4+E(9)^5,
        0,
        2,
        E(9)^4+E(9)^5,
        -1,
        -1*E(9)+E(9)^2+-1*E(9)^4,
        E(9)+-1*E(9)^2+-1*E(9)^5,
        0
      ],
      [
        2,
        -1*E(9)+E(9)^2+-1*E(9)^4,
        E(9)^4+E(9)^5,
        -1,
        E(9)+-1*E(9)^2+-1*E(9)^5,
        0,
        2,
        E(9)+-1*E(9)^2+-1*E(9)^5,
        -1,
        E(9)^4+E(9)^5,
        -1*E(9)+E(9)^2+-1*E(9)^4,
        0
      ],
      [ 2, -1, -1, 2, -1, 0, 2, -1, 2, -1, -1, 0 ],
      [
        2,
        E(9)^4+E(9)^5,
        E(9)+-1*E(9)^2+-1*E(9)^5,
        -1,
        -1*E(9)+E(9)^2+-1*E(9)^4,
        0,
        2,
        -1*E(9)+E(9)^2+-1*E(9)^4,
        -1,
        E(9)+-1*E(9)^2+-1*E(9)^5,
        E(9)^4+E(9)^5,
        0
      ],
      [ 1, 1, 1, 1, 1, 1, -1, -1, -1, -1, -1, -1 ],
      [ 1, 1, 1, 1, 1, -1, -1, -1, -1, -1, -1, 1 ],
      [
        2,
        E(9)+-1*E(9)^2+-1*E(9)^5,
        -1*E(9)+E(9)^2+-1*E(9)^4,
        -1,
        E(9)^4+E(9)^5,
        0,
        -2,
        -1*E(9)^4+-1*E(9)^5,
        1,
        E(9)+-1*E(9)^2+E(9)^4,
        -1*E(9)+E(9)^2+E(9)^5,
        0
      ],
      [
        2,
        -1*E(9)+E(9)^2+-1*E(9)^4,
        E(9)^4+E(9)^5,
        -1,
        E(9)+-1*E(9)^2+-1*E(9)^5,
        0,
        -2,
        -1*E(9)+E(9)^2+E(9)^5,
        1,
        -1*E(9)^4+-1*E(9)^5,
        E(9)+-1*E(9)^2+E(9)^4,
        0
      ],
      [ 2, -1, -1, 2, -1, 0, -2, 1, -2, 1, 1, 0 ],
      [
        2,
        E(9)^4+E(9)^5,
        E(9)+-1*E(9)^2+-1*E(9)^5,
        -1,
        -1*E(9)+E(9)^2+-1*E(9)^4,
        0,
        -2,
        E(9)+-1*E(9)^2+E(9)^4,
        1,
        -1*E(9)+E(9)^2+E(9)^5,
        -1*E(9)^4+-1*E(9)^5,
        0
      ]
    ],
    ("classes") := [
      [ "E" ],
      [ "C9" ],
      [ "C92" ],
      [ "C3" ],
      [ "C94" ],
      [ "C2" ],
      [ "i" ],
      [ "S18" ],
      [ "S6" ],
      [ "S185" ],
      [ "S187" ],
      [ "sd" ]
    ],
    ("rows") := [
      [ "A1g" ],
      [ "A2g" ],
      [ "E1g" ],
      [ "E2g" ],
      [ "E3g" ],
      [ "E4g" ],
      [ "A1u" ],
      [ "A2u" ],
      [ "E1u" ],
      [ "E2u" ],
      [ "E3u" ],
      [ "E4u" ]
    ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := "rotation/D9d#/clebsch_gordan/products/0/couplings/0",
      ("case") := "a",
      ("irrep") := "A1g"
    ),
    rec(
      ("N") := "rotation/D9d#/clebsch_gordan/products/12/couplings/0",
      ("case") := "a",
      ("irrep") := "A2g"
    ),
    rec(
      ("N") := "rotation/D9d#/clebsch_gordan/products/23/couplings/0",
      ("case") := "a",
      ("irrep") := "E1g"
    ),
    rec(
      ("N") := "rotation/D9d#/clebsch_gordan/products/33/couplings/0",
      ("case") := "a",
      ("irrep") := "E2g"
    ),
    rec(
      ("N") := "rotation/D9d#/clebsch_gordan/products/42/couplings/0",
      ("case") := "a",
      ("irrep") := "E3g"
    ),
    rec(
      ("N") := "rotation/D9d#/clebsch_gordan/products/50/couplings/0",
      ("case") := "a",
      ("irrep") := "E4g"
    ),
    rec(
      ("N") := "rotation/D9d#/clebsch_gordan/products/57/couplings/0",
      ("case") := "a",
      ("irrep") := "A1u"
    ),
    rec(
      ("N") := "rotation/D9d#/clebsch_gordan/products/63/couplings/0",
      ("case") := "a",
      ("irrep") := "A2u"
    ),
    rec(
      ("N") := "rotation/D9d#/clebsch_gordan/products/68/couplings/0",
      ("case") := "a",
      ("irrep") := "E1u"
    ),
    rec(
      ("N") := "rotation/D9d#/clebsch_gordan/products/72/couplings/0",
      ("case") := "a",
      ("irrep") := "E2u"
    ),
    rec(
      ("N") := "rotation/D9d#/clebsch_gordan/products/75/couplings/0",
      ("case") := "a",
      ("irrep") := "E3u"
    ),
    rec(
      ("N") := "rotation/D9d#/clebsch_gordan/products/77/couplings/0",
      ("case") := "a",
      ("irrep") := "E4u"
    )
  ],
  ("fusion") := rec(
    ("corepresentations") := [ "A1g", "A2g", "E1g", "E2g", "E3g", "E4g", "A1u", "A2u", "E1u", "E2u", "E3u", "E4u" ],
    ("products") := [
      rec(
        ("a") := "A1g",
        ("b") := "A1g",
        ("terms") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "A2g",
        ("terms") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E1g",
        ("terms") := [ rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E2g",
        ("terms") := [ rec( ("corepresentation") := "E2g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E3g",
        ("terms") := [ rec( ("corepresentation") := "E3g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E4g",
        ("terms") := [ rec( ("corepresentation") := "E4g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "A1u",
        ("terms") := [ rec( ("corepresentation") := "A1u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "A2u",
        ("terms") := [ rec( ("corepresentation") := "A2u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E1u",
        ("terms") := [ rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E2u",
        ("terms") := [ rec( ("corepresentation") := "E2u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E3u",
        ("terms") := [ rec( ("corepresentation") := "E3u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1g",
        ("b") := "E4u",
        ("terms") := [ rec( ("corepresentation") := "E4u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "A2g",
        ("terms") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E1g",
        ("terms") := [ rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E2g",
        ("terms") := [ rec( ("corepresentation") := "E2g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E3g",
        ("terms") := [ rec( ("corepresentation") := "E3g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E4g",
        ("terms") := [ rec( ("corepresentation") := "E4g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "A1u",
        ("terms") := [ rec( ("corepresentation") := "A2u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "A2u",
        ("terms") := [ rec( ("corepresentation") := "A1u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E1u",
        ("terms") := [ rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E2u",
        ("terms") := [ rec( ("corepresentation") := "E2u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E3u",
        ("terms") := [ rec( ("corepresentation") := "E3u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2g",
        ("b") := "E4u",
        ("terms") := [ rec( ("corepresentation") := "E4u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E1g",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E2g",
        ("terms") := [
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E3g",
        ("terms") := [
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E4g",
        ("terms") := [
          rec( ("corepresentation") := "E3g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "A1u",
        ("terms") := [ rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "A2u",
        ("terms") := [ rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E1u",
        ("terms") := [
          rec( ("corepresentation") := "A1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E2u",
        ("terms") := [
          rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E3u",
        ("terms") := [
          rec( ("corepresentation") := "E2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1g",
        ("b") := "E4u",
        ("terms") := [
          rec( ("corepresentation") := "E3u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E2g",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E3g",
        ("terms") := [
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E4g",
        ("terms") := [
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "A1u",
        ("terms") := [ rec( ("corepresentation") := "E2u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "A2u",
        ("terms") := [ rec( ("corepresentation") := "E2u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E1u",
        ("terms") := [
          rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E2u",
        ("terms") := [
          rec( ("corepresentation") := "A1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E3u",
        ("terms") := [
          rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2g",
        ("b") := "E4u",
        ("terms") := [
          rec( ("corepresentation") := "E2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E3g",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E4g",
        ("terms") := [
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "A1u",
        ("terms") := [ rec( ("corepresentation") := "E3u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "A2u",
        ("terms") := [ rec( ("corepresentation") := "E3u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E1u",
        ("terms") := [
          rec( ("corepresentation") := "E2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E2u",
        ("terms") := [
          rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E3u",
        ("terms") := [
          rec( ("corepresentation") := "A1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3g",
        ("b") := "E4u",
        ("terms") := [
          rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E4g",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "A1u",
        ("terms") := [ rec( ("corepresentation") := "E4u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "A2u",
        ("terms") := [ rec( ("corepresentation") := "E4u", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E1u",
        ("terms") := [
          rec( ("corepresentation") := "E3u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E2u",
        ("terms") := [
          rec( ("corepresentation") := "E2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E3u",
        ("terms") := [
          rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4g",
        ("b") := "E4u",
        ("terms") := [
          rec( ("corepresentation") := "A1u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2u", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E1u", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "A1u",
        ("terms") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "A2u",
        ("terms") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E1u",
        ("terms") := [ rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E2u",
        ("terms") := [ rec( ("corepresentation") := "E2g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E3u",
        ("terms") := [ rec( ("corepresentation") := "E3g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A1u",
        ("b") := "E4u",
        ("terms") := [ rec( ("corepresentation") := "E4g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "A2u",
        ("terms") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E1u",
        ("terms") := [ rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E2u",
        ("terms") := [ rec( ("corepresentation") := "E2g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E3u",
        ("terms") := [ rec( ("corepresentation") := "E3g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "A2u",
        ("b") := "E4u",
        ("terms") := [ rec( ("corepresentation") := "E4g", ("multiplicity") := 1 ) ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E1u",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E2u",
        ("terms") := [
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E3u",
        ("terms") := [
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E1u",
        ("b") := "E4u",
        ("terms") := [
          rec( ("corepresentation") := "E3g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E2u",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E3u",
        ("terms") := [
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E2u",
        ("b") := "E4u",
        ("terms") := [
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E3u",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E3g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E3u",
        ("b") := "E4u",
        ("terms") := [
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
        ]
      ),
      rec(
        ("a") := "E4u",
        ("b") := "E4u",
        ("terms") := [
          rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
          rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "rotation/D9d#",
    ("abstract_type") := "Z_2 x Z_2 x Dih(18)",
    ("alternative_names") := [ rec( ("source") := "ChenGuLiuWen2013", ("symbol") := "D_9d x Z_2^T" ) ],
    ("centralizer") := rec( ("normalizer_index") := 18, ("symbol") := "C_2h1'" ),
    ("gap_smallgroup_id") := [ 72, 17 ],
    ("hermann_mauguin") := "-9m1'",
    ("images") := rec(
      ("axial_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/D9#"
      ),
      ("axial_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/D9d#"
      ),
      ("polar_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/D9d#"
      ),
      ("polar_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/D9d#"
      )
    ),
    ("magnetic_type") := "II",
    ("normalizer") := rec( ("index") := 2, ("symbol") := "D_18h1'" ),
    ("preimage") := "magnetic-double/2D9d-1p#",
    ("symbol") := "D_9d1'",
    ("symmetry_number") := "rotation/D9d#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("bases") := "rotation/D9d#/subduction_basis",
    ("corepresentations") := [
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "A1g",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "1" ) ], ("degree") := 1 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "A2g",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "2" ) ], ("degree") := 2 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "E1g",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [ rec( ("e") := 1, ("exponents") := "1,1" ) ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("exponents") := "9,0", ("q") := [ 1, 1 ] ),
              rec( ("exponents") := "0,9", ("q") := [ -1, 1 ] )
            ],
            ("degree") := 9,
            ("factor") := E(4)
          )
        ],
        ("hilbert_series") := rec(
          ("denominator") := "rotation/D9d#/subduction_unitary/levels/0/symmetric/generating_function/denominator",
          ("numerator") := "rotation/D9d#/subduction_unitary/levels/0/symmetric/generating_function/numerators/0/coefficients"
        )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "E2g",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [ rec( ("e") := 1, ("exponents") := "1,1" ) ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("e") := 1, ("exponents") := "9,0" ),
              rec( ("e") := 1, ("exponents") := "0,9" )
            ],
            ("degree") := 9
          )
        ],
        ("hilbert_series") := rec(
          ("denominator") := "rotation/D9d#/subduction_unitary/levels/1/symmetric/generating_function/denominator",
          ("numerator") := "rotation/D9d#/subduction_unitary/levels/1/symmetric/generating_function/numerators/0/coefficients"
        )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "E3g",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [ rec( ("e") := 1, ("exponents") := "1,1" ) ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("exponents") := "3,0", ("q") := [ 1, 1 ] ),
              rec( ("exponents") := "0,3", ("q") := [ -1, 1 ] )
            ],
            ("degree") := 3,
            ("factor") := E(4)
          )
        ],
        ("hilbert_series") := rec(
          ("denominator") := "rotation/D9d#/subduction_unitary/levels/2/symmetric/generating_function/denominator",
          ("numerator") := "rotation/D9d#/subduction_unitary/levels/2/symmetric/generating_function/numerators/0/coefficients"
        )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "E4g",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [ rec( ("e") := 1, ("exponents") := "1,1" ) ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("e") := 1, ("exponents") := "9,0" ),
              rec( ("e") := 1, ("exponents") := "0,9" )
            ],
            ("degree") := 9
          )
        ],
        ("hilbert_series") := rec(
          ("denominator") := "rotation/D9d#/subduction_unitary/levels/3/symmetric/generating_function/denominator",
          ("numerator") := "rotation/D9d#/subduction_unitary/levels/3/symmetric/generating_function/numerators/0/coefficients"
        )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "A1u",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "2" ) ], ("degree") := 2 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "A2u",
        ("dim") := 1,
        ("generators") := [
          rec( ("components") := [ rec( ("e") := 1, ("exponents") := "2" ) ], ("degree") := 2 )
        ],
        ("hilbert_series") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "E1u",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [ rec( ("e") := 1, ("exponents") := "1,1" ) ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("e") := 1, ("exponents") := "18,0" ),
              rec( ("e") := 1, ("exponents") := "0,18" )
            ],
            ("degree") := 18
          )
        ],
        ("hilbert_series") := rec(
          ("denominator") := "rotation/D9d#/subduction_unitary/levels/4/symmetric/generating_function/denominator",
          ("numerator") := "rotation/D9d#/subduction_unitary/levels/4/symmetric/generating_function/numerators/0/coefficients"
        )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "E2u",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [ rec( ("e") := 1, ("exponents") := "1,1" ) ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("e") := 1, ("exponents") := "18,0" ),
              rec( ("e") := 1, ("exponents") := "0,18" )
            ],
            ("degree") := 18
          )
        ],
        ("hilbert_series") := rec(
          ("denominator") := "rotation/D9d#/subduction_unitary/levels/5/symmetric/generating_function/denominator",
          ("numerator") := "rotation/D9d#/subduction_unitary/levels/5/symmetric/generating_function/numerators/0/coefficients"
        )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "E3u",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [ rec( ("e") := 1, ("exponents") := "1,1" ) ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("e") := 1, ("exponents") := "6,0" ),
              rec( ("e") := 1, ("exponents") := "0,6" )
            ],
            ("degree") := 6
          )
        ],
        ("hilbert_series") := rec(
          ("denominator") := "rotation/D9d#/subduction_unitary/levels/6/symmetric/generating_function/denominator",
          ("numerator") := "rotation/D9d#/subduction_unitary/levels/6/symmetric/generating_function/numerators/0/coefficients"
        )
      ),
      rec(
        ("case") := "a",
        ("complete") := true,
        ("corepresentation") := "E4u",
        ("dim") := 2,
        ("generators") := [
          rec(
            ("components") := [ rec( ("e") := 1, ("exponents") := "1,1" ) ],
            ("degree") := 2
          ),
          rec(
            ("components") := [
              rec( ("e") := 1, ("exponents") := "18,0" ),
              rec( ("e") := 1, ("exponents") := "0,18" )
            ],
            ("degree") := 18
          )
        ],
        ("hilbert_series") := rec(
          ("denominator") := "rotation/D9d#/subduction_unitary/levels/7/symmetric/generating_function/denominator",
          ("numerator") := "rotation/D9d#/subduction_unitary/levels/7/symmetric/generating_function/numerators/0/coefficients"
        )
      )
    ],
    ("multipoles") := [
      rec(
        ("J") := 0,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D9d#/subduction_o3/parities/g/table/0/A1g"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D9d#/subduction_o3/parities/u/table/1/A1g"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D9d#/subduction_o3/parities/g/table/2/A1g"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D9d#/subduction_o3/parities/u/table/3/A1g"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric",
        ("multiplicity") := "rotation/D9d#/subduction_o3/parities/g/table/4/A1g"
      ),
      rec(
        ("J") := 0,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D9d#/subduction_o3/parities/u/table/0/A1g"
      ),
      rec(
        ("J") := 1,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D9d#/subduction_o3/parities/g/table/1/A1g"
      ),
      rec(
        ("J") := 2,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D9d#/subduction_o3/parities/u/table/2/A1g"
      ),
      rec(
        ("J") := 3,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D9d#/subduction_o3/parities/g/table/3/A1g"
      ),
      rec(
        ("J") := 4,
        ("kind") := "electric-toroidal",
        ("multiplicity") := "rotation/D9d#/subduction_o3/parities/u/table/4/A1g"
      )
    ],
    ("rings") := rec(
      ("axial_even") := "rotation/D9#/invariants",
      ("axial_odd") := "rotation/D9d#/invariants",
      ("polar_even") := "rotation/D9d#/invariants",
      ("polar_odd") := "rotation/D9d#/invariants"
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
        "rotation/D9d#/invariants/vector_pairs/1/polynomials/4",
        rec( ("a") := 3, ("b") := 1, ("basis") := [] )
      ]
    ),
    ("vector_pairs") := [
      rec(
        ("counts") := "rotation/D9d#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_even", "polar_even" ],
        ("polynomials") := "rotation/D9d#/invariants/vector_pairs/0/polynomials"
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
          "rotation/D9d#/invariants/vector_pairs/0/polynomials/4",
          rec( ("a") := 3, ("b") := 1, ("basis") := [] )
        ]
      ),
      rec(
        ("counts") := "rotation/D9d#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_even", "axial_even" ],
        ("polynomials") := "rotation/D9d#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/D9d#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_odd", "polar_odd" ],
        ("polynomials") := "rotation/D9d#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := "rotation/D9d#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_odd", "axial_even" ],
        ("polynomials") := "rotation/D9d#/invariants/vector_pairs/1/polynomials"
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
          "rotation/D9d#/invariants/vector_pairs/1/polynomials/4",
          rec( ("a") := 3, ("b") := 1, ("basis") := [] )
        ]
      ),
      rec(
        ("counts") := "rotation/D9d#/invariants/vector_pairs/2/counts",
        ("kinds") := [ "axial_even", "axial_even" ],
        ("polynomials") := "rotation/D9d#/invariants/vector_pairs/2/polynomials"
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
          "rotation/D9d#/invariants/vector_pairs/2/polynomials/4",
          rec( ("a") := 3, ("b") := 1, ("basis") := [] )
        ]
      ),
      rec(
        ("counts") := "rotation/D9d#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "axial_odd", "axial_odd" ],
        ("polynomials") := "rotation/D9d#/invariants/vector_pairs/0/polynomials"
      )
    ]
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/D9d-1p.json.gz",
    ("levels") := [
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "A1g",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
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
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "A2g",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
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
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "E1g",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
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
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 2, 18 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "E2g",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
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
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 2 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 2, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 2, 18 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "E3g",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E3g", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 3, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 1, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 18 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "E4g",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 1, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("electric") := [ 2 ], ("electric-toroidal") := [ 1 ], ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 2, 0, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 2, 18 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "A1u",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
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
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 1,
        ("kramers") := false,
        ("level") := "A2u",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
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
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [] ),
          ("magnetic-toroidal") := rec( ("denominator") := [ 1, 1 ], ("numerator") := [] )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "E1u",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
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
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 2, 18 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "E2u",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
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
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 2 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 2, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 2, 18 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "E3u",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E3g", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 3, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 0, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [ 2, 6 ], ("numerator") := [ 0, 0, 0, 1, 0, 0, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [ 2, 18 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("case") := "a",
        ("dimension") := 2,
        ("kramers") := false,
        ("level") := "E4u",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("dipolar") := 1,
          ("first_rank_splitting") := rec( ("even") := 1, ("odd") := 1 ),
          ("g_matrix_rank") := 1,
          ("octupolar") := 0,
          ("operator_span") := 1,
          ("splits_first_order") := rec( ("electric") := [ 2 ], ("electric-toroidal") := [ 1 ], ("magnetic") := [ 1 ] )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 2, 0, 2 ] ),
          ("electric-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1 ]
          ),
          ("magnetic") := rec( ("denominator") := [ 2, 18 ], ("numerator") := [ 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ] ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1 ]
          )
        )
      ),
      rec(
        ("dimension") := 3,
        ("kramers") := false,
        ("level") := "D(1)",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1g", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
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
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 2, 0, 2, 0, 0, 0, 0, 0, 2, 0, 3, 0, 1, 0, 0, 0, 1, 0, 1 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 1, 0, 1, 0, 0, 0, 1, 0, 3, 0, 2, 0, 0, 0, 0, 0, 2, 0, 2 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 1, 0, 0, 0, 0, 0, 1 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2 ]
          )
        )
      ),
      rec(
        ("dimension") := 5,
        ("kramers") := false,
        ("level") := "D(2)",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "A1g", ("multiplicity") := 3 ),
            rec( ("corepresentation") := "E1g", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "E2g", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "E3g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "A2g", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "E1g", ("multiplicity") := 2 ),
            rec( ("corepresentation") := "E2g", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "E3g", ("multiplicity") := 1 )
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
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 3, 0, 4, 0, 2, 0, 2, 0, 4, 0, 5, 0, 3, 0, 2, 0, 3, 0, 2 ]
          ),
          ("electric-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 2, 0, 3, 0, 2, 0, 3, 0, 5, 0, 4, 0, 2, 0, 2, 0, 4, 0, 3 ]
          ),
          ("magnetic") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 4, 0, 2, 0, 0, 0, 2, 0, 4, 0, 3, 0, 1, 0, 1, 0, 3 ]
          ),
          ("magnetic-toroidal") := rec(
            ("denominator") := [ 2, 18 ],
            ("numerator") := [ 0, 0, 3, 0, 1, 0, 1, 0, 3, 0, 4, 0, 2, 0, 0, 0, 2, 0, 4 ]
          )
        )
      )
    ]
  ),
  ("permutation_representations") := "rotation/D9d#/permutation_representations",
  ("schema") := "point-group-atlas/magnetic/group/1",
  ("subduction_corepresentations") := rec(
    ("J_max") := 6,
    ("g") := [
      rec(
        ("A1g") := 1,
        ("A1u") := 0,
        ("A2g") := 0,
        ("A2u") := 0,
        ("E1g") := 0,
        ("E1u") := 0,
        ("E2g") := 0,
        ("E2u") := 0,
        ("E3g") := 0,
        ("E3u") := 0,
        ("E4g") := 0,
        ("E4u") := 0
      ),
      rec(
        ("A1g") := 0,
        ("A1u") := 0,
        ("A2g") := 1,
        ("A2u") := 0,
        ("E1g") := 1,
        ("E1u") := 0,
        ("E2g") := 0,
        ("E2u") := 0,
        ("E3g") := 0,
        ("E3u") := 0,
        ("E4g") := 0,
        ("E4u") := 0
      ),
      rec(
        ("A1g") := 1,
        ("A1u") := 0,
        ("A2g") := 0,
        ("A2u") := 0,
        ("E1g") := 1,
        ("E1u") := 0,
        ("E2g") := 1,
        ("E2u") := 0,
        ("E3g") := 0,
        ("E3u") := 0,
        ("E4g") := 0,
        ("E4u") := 0
      ),
      rec(
        ("A1g") := 0,
        ("A1u") := 0,
        ("A2g") := 1,
        ("A2u") := 0,
        ("E1g") := 1,
        ("E1u") := 0,
        ("E2g") := 1,
        ("E2u") := 0,
        ("E3g") := 1,
        ("E3u") := 0,
        ("E4g") := 0,
        ("E4u") := 0
      ),
      rec(
        ("A1g") := 1,
        ("A1u") := 0,
        ("A2g") := 0,
        ("A2u") := 0,
        ("E1g") := 1,
        ("E1u") := 0,
        ("E2g") := 1,
        ("E2u") := 0,
        ("E3g") := 1,
        ("E3u") := 0,
        ("E4g") := 1,
        ("E4u") := 0
      ),
      rec(
        ("A1g") := 0,
        ("A1u") := 0,
        ("A2g") := 1,
        ("A2u") := 0,
        ("E1g") := 1,
        ("E1u") := 0,
        ("E2g") := 1,
        ("E2u") := 0,
        ("E3g") := 1,
        ("E3u") := 0,
        ("E4g") := 2,
        ("E4u") := 0
      ),
      rec(
        ("A1g") := 1,
        ("A1u") := 0,
        ("A2g") := 0,
        ("A2u") := 0,
        ("E1g") := 1,
        ("E1u") := 0,
        ("E2g") := 1,
        ("E2u") := 0,
        ("E3g") := 2,
        ("E3u") := 0,
        ("E4g") := 2,
        ("E4u") := 0
      )
    ],
    ("u") := [
      rec(
        ("A1g") := 0,
        ("A1u") := 1,
        ("A2g") := 0,
        ("A2u") := 0,
        ("E1g") := 0,
        ("E1u") := 0,
        ("E2g") := 0,
        ("E2u") := 0,
        ("E3g") := 0,
        ("E3u") := 0,
        ("E4g") := 0,
        ("E4u") := 0
      ),
      rec(
        ("A1g") := 0,
        ("A1u") := 0,
        ("A2g") := 0,
        ("A2u") := 1,
        ("E1g") := 0,
        ("E1u") := 1,
        ("E2g") := 0,
        ("E2u") := 0,
        ("E3g") := 0,
        ("E3u") := 0,
        ("E4g") := 0,
        ("E4u") := 0
      ),
      rec(
        ("A1g") := 0,
        ("A1u") := 1,
        ("A2g") := 0,
        ("A2u") := 0,
        ("E1g") := 0,
        ("E1u") := 1,
        ("E2g") := 0,
        ("E2u") := 1,
        ("E3g") := 0,
        ("E3u") := 0,
        ("E4g") := 0,
        ("E4u") := 0
      ),
      rec(
        ("A1g") := 0,
        ("A1u") := 0,
        ("A2g") := 0,
        ("A2u") := 1,
        ("E1g") := 0,
        ("E1u") := 1,
        ("E2g") := 0,
        ("E2u") := 1,
        ("E3g") := 0,
        ("E3u") := 1,
        ("E4g") := 0,
        ("E4u") := 0
      ),
      rec(
        ("A1g") := 0,
        ("A1u") := 1,
        ("A2g") := 0,
        ("A2u") := 0,
        ("E1g") := 0,
        ("E1u") := 1,
        ("E2g") := 0,
        ("E2u") := 1,
        ("E3g") := 0,
        ("E3u") := 1,
        ("E4g") := 0,
        ("E4u") := 1
      ),
      rec(
        ("A1g") := 0,
        ("A1u") := 0,
        ("A2g") := 0,
        ("A2u") := 1,
        ("E1g") := 0,
        ("E1u") := 1,
        ("E2g") := 0,
        ("E2u") := 1,
        ("E3g") := 0,
        ("E3u") := 1,
        ("E4g") := 0,
        ("E4u") := 2
      ),
      rec(
        ("A1g") := 0,
        ("A1u") := 1,
        ("A2g") := 0,
        ("A2u") := 0,
        ("E1g") := 0,
        ("E1u") := 1,
        ("E2g") := 0,
        ("E2u") := 1,
        ("E3g") := 0,
        ("E3u") := 2,
        ("E4g") := 0,
        ("E4u") := 2
      )
    ]
  ),
  ("subduction_o3") := "rotation/D9d#/subduction_o3",
  ("subgroup_lattice") := rec(
    ("nodes") := [
      rec(
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [],
        ("id") := "n00",
        ("magnetic_type") := "I",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n47",
        ("order") := 1,
        ("record") := "rotation/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 9,
        ("covers") := [ "n00" ],
        ("id") := "n01",
        ("magnetic_type") := "I",
        ("node") := "n01",
        ("normal") := false,
        ("normalizer") := "n23",
        ("order") := 2,
        ("record") := "rotation/C2#",
        ("symbol") := "C_2"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n02",
        ("magnetic_type") := "I",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n47",
        ("order") := 2,
        ("record") := "rotation/S2#",
        ("symbol") := "S_2"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 9,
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
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n04",
        ("magnetic_type") := "II",
        ("node") := "n00",
        ("normal") := true,
        ("normalizer") := "n47",
        ("order") := 2,
        ("record") := "magnetic/C1-1p#",
        ("symbol") := "C_11'"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 9,
        ("covers") := [ "n00" ],
        ("id") := "n05",
        ("magnetic_type") := "III",
        ("node") := "n01",
        ("normal") := false,
        ("normalizer") := "n23",
        ("order") := 2,
        ("record") := "magnetic/C2-C1#",
        ("symbol") := "C_2(C_1)",
        ("unitary") := rec( ("member") := 0, ("node") := "n00" )
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n06",
        ("magnetic_type") := "III",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n47",
        ("order") := 2,
        ("record") := "magnetic/S2-C1#",
        ("symbol") := "S_2(C_1)",
        ("unitary") := rec( ("member") := 0, ("node") := "n00" )
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 9,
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
        ("centralizer") := "n42",
        ("class_size") := 1,
        ("covers") := [ "n00" ],
        ("id") := "n08",
        ("magnetic_type") := "I",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n47",
        ("order") := 3,
        ("record") := "rotation/C3#",
        ("symbol") := "C_3"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 9,
        ("covers") := [ "n01", "n02", "n03" ],
        ("id") := "n09",
        ("magnetic_type") := "I",
        ("node") := "n05",
        ("normal") := false,
        ("normalizer") := "n23",
        ("order") := 4,
        ("record") := "rotation/C2h#",
        ("symbol") := "C_2h"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 9,
        ("covers") := [ "n01", "n04", "n05" ],
        ("id") := "n10",
        ("magnetic_type") := "II",
        ("node") := "n01",
        ("normal") := false,
        ("normalizer") := "n23",
        ("order") := 4,
        ("record") := "magnetic/C2-1p#",
        ("symbol") := "C_21'"
      ),
      rec(
        ("centralizer") := "n47",
        ("class_size") := 1,
        ("covers") := [ "n02", "n04", "n06" ],
        ("id") := "n11",
        ("magnetic_type") := "II",
        ("node") := "n02",
        ("normal") := true,
        ("normalizer") := "n47",
        ("order") := 4,
        ("record") := "magnetic/S2-1p#",
        ("symbol") := "S_21'"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 9,
        ("covers") := [ "n03", "n04", "n07" ],
        ("id") := "n12",
        ("magnetic_type") := "II",
        ("node") := "n03",
        ("normal") := false,
        ("normalizer") := "n23",
        ("order") := 4,
        ("record") := "magnetic/C1v-1p#",
        ("symbol") := "C_1v1'"
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 9,
        ("covers") := [ "n01", "n06", "n07" ],
        ("id") := "n13",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := false,
        ("normalizer") := "n23",
        ("order") := 4,
        ("record") := "magnetic/C2h-C2#",
        ("symbol") := "C_2h(C_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n01" )
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 9,
        ("covers") := [ "n02", "n05", "n07" ],
        ("id") := "n14",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := false,
        ("normalizer") := "n23",
        ("order") := 4,
        ("record") := "magnetic/C2h-S2#",
        ("symbol") := "C_2h(S_2)",
        ("unitary") := rec( ("member") := 0, ("node") := "n02" )
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 9,
        ("covers") := [ "n03", "n05", "n06" ],
        ("id") := "n15",
        ("magnetic_type") := "III",
        ("node") := "n05",
        ("normal") := false,
        ("normalizer") := "n23",
        ("order") := 4,
        ("record") := "magnetic/C2h-C1v#",
        ("symbol") := "C_2h(C_1v)",
        ("unitary") := rec( ("member") := 4, ("node") := "n03" )
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 3,
        ("covers") := [ "n01", "n08" ],
        ("id") := "n16",
        ("magnetic_type") := "I",
        ("node") := "n06",
        ("normal") := false,
        ("normalizer") := "n39",
        ("order") := 6,
        ("record") := "rotation/D3#",
        ("symbol") := "D_3"
      ),
      rec(
        ("centralizer") := "n42",
        ("class_size") := 1,
        ("covers") := [ "n02", "n08" ],
        ("id") := "n17",
        ("magnetic_type") := "I",
        ("node") := "n07",
        ("normal") := true,
        ("normalizer") := "n47",
        ("order") := 6,
        ("record") := "rotation/S6#",
        ("symbol") := "S_6"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 3,
        ("covers") := [ "n03", "n08" ],
        ("id") := "n18",
        ("magnetic_type") := "I",
        ("node") := "n08",
        ("normal") := false,
        ("normalizer") := "n39",
        ("order") := 6,
        ("record") := "rotation/C3v#",
        ("symbol") := "C_3v"
      ),
      rec(
        ("centralizer") := "n42",
        ("class_size") := 1,
        ("covers") := [ "n04", "n08" ],
        ("id") := "n19",
        ("magnetic_type") := "II",
        ("node") := "n04",
        ("normal") := true,
        ("normalizer") := "n47",
        ("order") := 6,
        ("record") := "magnetic/C3-1p#",
        ("symbol") := "C_31'"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 3,
        ("covers") := [ "n05", "n08" ],
        ("id") := "n20",
        ("magnetic_type") := "III",
        ("node") := "n06",
        ("normal") := false,
        ("normalizer") := "n39",
        ("order") := 6,
        ("record") := "magnetic/D3-C3#",
        ("symbol") := "D_3(C_3)",
        ("unitary") := rec( ("member") := 0, ("node") := "n04" )
      ),
      rec(
        ("centralizer") := "n42",
        ("class_size") := 1,
        ("covers") := [ "n06", "n08" ],
        ("id") := "n21",
        ("magnetic_type") := "III",
        ("node") := "n07",
        ("normal") := true,
        ("normalizer") := "n47",
        ("order") := 6,
        ("record") := "magnetic/S6-C3#",
        ("symbol") := "S_6(C_3)",
        ("unitary") := rec( ("member") := 0, ("node") := "n04" )
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 3,
        ("covers") := [ "n07", "n08" ],
        ("id") := "n22",
        ("magnetic_type") := "III",
        ("node") := "n08",
        ("normal") := false,
        ("normalizer") := "n39",
        ("order") := 6,
        ("record") := "magnetic/C3v-C3#",
        ("symbol") := "C_3v(C_3)",
        ("unitary") := rec( ("member") := 0, ("node") := "n04" )
      ),
      rec(
        ("centralizer") := "n23",
        ("class_size") := 9,
        ("covers") := [ "n09", "n10", "n11", "n12", "n13", "n14", "n15" ],
        ("id") := "n23",
        ("magnetic_type") := "II",
        ("node") := "n05",
        ("normal") := false,
        ("normalizer") := "n23",
        ("order") := 8,
        ("record") := "magnetic/C2h-1p#",
        ("symbol") := "C_2h1'"
      ),
      rec(
        ("centralizer") := "n42",
        ("class_size") := 1,
        ("covers") := [ "n08" ],
        ("id") := "n24",
        ("magnetic_type") := "I",
        ("node") := "n09",
        ("normal") := true,
        ("normalizer") := "n47",
        ("order") := 9,
        ("record") := "rotation/C9#",
        ("symbol") := "C_9"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 3,
        ("covers") := [ "n09", "n16", "n17", "n18" ],
        ("id") := "n25",
        ("magnetic_type") := "I",
        ("node") := "n10",
        ("normal") := false,
        ("normalizer") := "n39",
        ("order") := 12,
        ("record") := "rotation/D3d#",
        ("symbol") := "D_3d"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 3,
        ("covers") := [ "n10", "n16", "n19", "n20" ],
        ("id") := "n26",
        ("magnetic_type") := "II",
        ("node") := "n06",
        ("normal") := false,
        ("normalizer") := "n39",
        ("order") := 12,
        ("record") := "magnetic/D3-1p#",
        ("symbol") := "D_31'"
      ),
      rec(
        ("centralizer") := "n42",
        ("class_size") := 1,
        ("covers") := [ "n11", "n17", "n19", "n21" ],
        ("id") := "n27",
        ("magnetic_type") := "II",
        ("node") := "n07",
        ("normal") := true,
        ("normalizer") := "n47",
        ("order") := 12,
        ("record") := "magnetic/S6-1p#",
        ("symbol") := "S_61'"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 3,
        ("covers") := [ "n12", "n18", "n19", "n22" ],
        ("id") := "n28",
        ("magnetic_type") := "II",
        ("node") := "n08",
        ("normal") := false,
        ("normalizer") := "n39",
        ("order") := 12,
        ("record") := "magnetic/C3v-1p#",
        ("symbol") := "C_3v1'"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 3,
        ("covers") := [ "n13", "n16", "n21", "n22" ],
        ("id") := "n29",
        ("magnetic_type") := "III",
        ("node") := "n10",
        ("normal") := false,
        ("normalizer") := "n39",
        ("order") := 12,
        ("record") := "magnetic/D3d-D3#",
        ("symbol") := "D_3d(D_3)",
        ("unitary") := rec( ("member") := 0, ("node") := "n06" )
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 3,
        ("covers") := [ "n14", "n17", "n20", "n22" ],
        ("id") := "n30",
        ("magnetic_type") := "III",
        ("node") := "n10",
        ("normal") := false,
        ("normalizer") := "n39",
        ("order") := 12,
        ("record") := "magnetic/D3d-S6#",
        ("symbol") := "D_3d(S_6)",
        ("unitary") := rec( ("member") := 0, ("node") := "n07" )
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 3,
        ("covers") := [ "n15", "n18", "n20", "n21" ],
        ("id") := "n31",
        ("magnetic_type") := "III",
        ("node") := "n10",
        ("normal") := false,
        ("normalizer") := "n39",
        ("order") := 12,
        ("record") := "magnetic/D3d-C3v#",
        ("symbol") := "D_3d(C_3v)",
        ("unitary") := rec( ("member") := 1, ("node") := "n08" )
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 1,
        ("covers") := [ "n16", "n24" ],
        ("id") := "n32",
        ("magnetic_type") := "I",
        ("node") := "n11",
        ("normal") := true,
        ("normalizer") := "n47",
        ("order") := 18,
        ("record") := "rotation/D9#",
        ("symbol") := "D_9"
      ),
      rec(
        ("centralizer") := "n42",
        ("class_size") := 1,
        ("covers") := [ "n17", "n24" ],
        ("id") := "n33",
        ("magnetic_type") := "I",
        ("node") := "n12",
        ("normal") := true,
        ("normalizer") := "n47",
        ("order") := 18,
        ("record") := "rotation/S18#",
        ("symbol") := "S_18"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 1,
        ("covers") := [ "n18", "n24" ],
        ("id") := "n34",
        ("magnetic_type") := "I",
        ("node") := "n13",
        ("normal") := true,
        ("normalizer") := "n47",
        ("order") := 18,
        ("record") := "rotation/C9v#",
        ("symbol") := "C_9v"
      ),
      rec(
        ("centralizer") := "n42",
        ("class_size") := 1,
        ("covers") := [ "n19", "n24" ],
        ("id") := "n35",
        ("magnetic_type") := "II",
        ("node") := "n09",
        ("normal") := true,
        ("normalizer") := "n47",
        ("order") := 18,
        ("record") := "magnetic/C9-1p#",
        ("symbol") := "C_91'"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 1,
        ("covers") := [ "n20", "n24" ],
        ("id") := "n36",
        ("magnetic_type") := "III",
        ("node") := "n11",
        ("normal") := true,
        ("normalizer") := "n47",
        ("order") := 18,
        ("record") := "magnetic/D9-C9#",
        ("symbol") := "D_9(C_9)",
        ("unitary") := rec( ("member") := 0, ("node") := "n09" )
      ),
      rec(
        ("centralizer") := "n42",
        ("class_size") := 1,
        ("covers") := [ "n21", "n24" ],
        ("id") := "n37",
        ("magnetic_type") := "III",
        ("node") := "n12",
        ("normal") := true,
        ("normalizer") := "n47",
        ("order") := 18,
        ("record") := "magnetic/S18-C9#",
        ("symbol") := "S_18(C_9)",
        ("unitary") := rec( ("member") := 0, ("node") := "n09" )
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 1,
        ("covers") := [ "n22", "n24" ],
        ("id") := "n38",
        ("magnetic_type") := "III",
        ("node") := "n13",
        ("normal") := true,
        ("normalizer") := "n47",
        ("order") := 18,
        ("record") := "magnetic/C9v-C9#",
        ("symbol") := "C_9v(C_9)",
        ("unitary") := rec( ("member") := 0, ("node") := "n09" )
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 3,
        ("covers") := [ "n23", "n25", "n26", "n27", "n28", "n29", "n30", "n31" ],
        ("id") := "n39",
        ("magnetic_type") := "II",
        ("node") := "n10",
        ("normal") := false,
        ("normalizer") := "n39",
        ("order") := 24,
        ("record") := "magnetic/D3d-1p#",
        ("symbol") := "D_3d1'"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 1,
        ("covers") := [ "n25", "n32", "n33", "n34" ],
        ("id") := "n40",
        ("magnetic_type") := "I",
        ("node") := "n14",
        ("normal") := true,
        ("normalizer") := "n47",
        ("order") := 36,
        ("record") := "rotation/D9d#",
        ("symbol") := "D_9d"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 1,
        ("covers") := [ "n26", "n32", "n35", "n36" ],
        ("id") := "n41",
        ("magnetic_type") := "II",
        ("node") := "n11",
        ("normal") := true,
        ("normalizer") := "n47",
        ("order") := 36,
        ("record") := "magnetic/D9-1p#",
        ("symbol") := "D_91'"
      ),
      rec(
        ("centralizer") := "n42",
        ("class_size") := 1,
        ("covers") := [ "n27", "n33", "n35", "n37" ],
        ("id") := "n42",
        ("magnetic_type") := "II",
        ("node") := "n12",
        ("normal") := true,
        ("normalizer") := "n47",
        ("order") := 36,
        ("record") := "magnetic/S18-1p#",
        ("symbol") := "S_181'"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 1,
        ("covers") := [ "n28", "n34", "n35", "n38" ],
        ("id") := "n43",
        ("magnetic_type") := "II",
        ("node") := "n13",
        ("normal") := true,
        ("normalizer") := "n47",
        ("order") := 36,
        ("record") := "magnetic/C9v-1p#",
        ("symbol") := "C_9v1'"
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 1,
        ("covers") := [ "n29", "n32", "n37", "n38" ],
        ("id") := "n44",
        ("magnetic_type") := "III",
        ("node") := "n14",
        ("normal") := true,
        ("normalizer") := "n47",
        ("order") := 36,
        ("record") := "magnetic/D9d-D9#",
        ("symbol") := "D_9d(D_9)",
        ("unitary") := rec( ("member") := 0, ("node") := "n11" )
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 1,
        ("covers") := [ "n30", "n33", "n36", "n38" ],
        ("id") := "n45",
        ("magnetic_type") := "III",
        ("node") := "n14",
        ("normal") := true,
        ("normalizer") := "n47",
        ("order") := 36,
        ("record") := "magnetic/D9d-S18#",
        ("symbol") := "D_9d(S_18)",
        ("unitary") := rec( ("member") := 0, ("node") := "n12" )
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 1,
        ("covers") := [ "n31", "n34", "n36", "n37" ],
        ("id") := "n46",
        ("magnetic_type") := "III",
        ("node") := "n14",
        ("normal") := true,
        ("normalizer") := "n47",
        ("order") := 36,
        ("record") := "magnetic/D9d-C9v#",
        ("symbol") := "D_9d(C_9v)",
        ("unitary") := rec( ("member") := 0, ("node") := "n13" )
      ),
      rec(
        ("centralizer") := "n11",
        ("class_size") := 1,
        ("covers") := [ "n39", "n40", "n41", "n42", "n43", "n44", "n45", "n46" ],
        ("id") := "n47",
        ("magnetic_type") := "II",
        ("node") := "n14",
        ("normal") := true,
        ("normalizer") := "n47",
        ("order") := 72,
        ("record") := "magnetic/D9d-1p#",
        ("symbol") := "D_9d1'"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "A1g",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "A2g",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E1g",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E1g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E3g", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E2g",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E2g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E3g", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E3g",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E3g", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E3g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E4g",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E3g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "A1u",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "A1u", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [],
      ("corepresentation") := "A2u",
      ("symmetrized_cube") := [ rec( ("corepresentation") := "A2u", ("multiplicity") := 1 ) ],
      ("symmetrized_square") := [ rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ) ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E1u",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E1u", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E3u", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E2g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E2u",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E2u", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E3u", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E4g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E3u",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "A1u", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "A2u", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E3u", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E3g", ("multiplicity") := 1 )
      ]
    ),
    rec(
      ("antisymmetrized_square") := [ rec( ("corepresentation") := "A2g", ("multiplicity") := 1 ) ],
      ("corepresentation") := "E4u",
      ("symmetrized_cube") := [
        rec( ("corepresentation") := "E3u", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E4u", ("multiplicity") := 1 )
      ],
      ("symmetrized_square") := [
        rec( ("corepresentation") := "A1g", ("multiplicity") := 1 ),
        rec( ("corepresentation") := "E1g", ("multiplicity") := 1 )
      ]
    )
  ],
  ("unitary_irreps") := "rotation/D9d#/character_table/irreps",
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
      ("level") := "A1g",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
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
      ("level") := "A2g",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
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
      ("level") := "E1g",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 1, 0, 1, 1, 0, 0, 0, 1, 1, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1 ]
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
      ("level") := "E2g",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 1, 0, 0, 0, 1, 2, 1, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 1, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 0, 0, 2 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 2 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 2 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 6, ("2,1") := 3, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 8, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E3g",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 1, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 12, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 3, ("1,3") := 9, ("2,1") := 3, ("2,2") := 12, ("3,1") := 9 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 12, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 12, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E4g",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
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
      ("level") := "A1u",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        )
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
      ("level") := "A2u",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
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
      ("level") := "E1u",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 1, 0, 1, 1, 0, 0, 0, 1, 1, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1 ]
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
      ("level") := "E2u",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 1, 0, 0, 0, 1, 2, 1, 0, 0, 0, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 1, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 0, 0, 2 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 2 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 2 ]
        )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 6, ("2,1") := 3, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 8, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 8, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E3u",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2, 2, 3 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 1, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 3, ("1,3") := 0, ("2,1") := 0, ("2,2") := 12, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 4, ("1,2") := 3, ("1,3") := 9, ("2,1") := 3, ("2,2") := 12, ("3,1") := 9 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 3, ("2,2") := 12, ("3,1") := 0 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 2, ("2,1") := 0, ("2,2") := 12, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("level") := "E4u",
      ("series") := rec(
        ("axial_even") := rec(
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 1 ]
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
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 2, 1, 2, 1, 0, 0, 0, 1, 2, 1, 2 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 2, 2, 2, 0, 0, 0, 0, 0, 2, 2, 3, 1, 1, 0, 0, 0, 1, 1, 1 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 2, 0, 2, 0, 0, 0, 0, 0, 2, 0, 3, 0, 1, 0, 0, 0, 1, 0, 1 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 2, 0, 2, 0, 0, 0, 0, 0, 2, 0, 3, 0, 1, 0, 0, 0, 1, 0, 1 ]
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
          ("denominator") := [ 2, 2, 9 ],
          ("numerator") := [ 3, 2, 4, 3, 2, 2, 2, 3, 4, 2, 3 ]
        ),
        ("axial_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 3, 4, 4, 2, 2, 0, 2, 2, 4, 4, 5, 3, 3, 1, 2, 1, 3, 3, 2 ]
        ),
        ("polar_even") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 3, 0, 4, 0, 2, 0, 2, 0, 4, 0, 5, 0, 3, 0, 2, 0, 3, 0, 2 ]
        ),
        ("polar_odd") := rec(
          ("denominator") := [ 2, 2, 18 ],
          ("numerator") := [ 3, 0, 4, 0, 2, 0, 2, 0, 4, 0, 5, 0, 3, 0, 2, 0, 3, 0, 2 ]
        )
      )
    )
  ]
);
