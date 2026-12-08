# SO3-1p (SO(3)1'): data/json/SO3-1p.json as a GAP record.
# Matrices of elements act on row vectors, a product of elements applies its left factor first, and a corepresentation is written in the order of operators (CONVENTIONS.md, sections 4.3 and 32.2).
o3m := rec(
  ("class_space") := "rotation/SO3#/character_functions/class_space",
  ("clebsch_gordan") := rec(
    ("J_max_tabulated") := 10,
    ("corepresentations") := [
      "D^(0)",
      "D^(1)",
      "D^(2)",
      "D^(3)",
      "D^(4)",
      "D^(5)",
      "D^(6)",
      "D^(7)",
      "D^(8)",
      "D^(9)",
      "D^(10)"
    ],
    ("group") := "SO(3)1'",
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "D^(0)",
        ("b") := "D^(0)",
        ("couplings") := [
          rec(
            ("c") := "D^(0)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/0/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(0)",
        ("b") := "D^(1)",
        ("couplings") := [
          rec(
            ("c") := "D^(1)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/1/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(0)",
        ("b") := "D^(2)",
        ("couplings") := [
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/2/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(0)",
        ("b") := "D^(3)",
        ("couplings") := [
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/3/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(0)",
        ("b") := "D^(4)",
        ("couplings") := [
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/4/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(0)",
        ("b") := "D^(5)",
        ("couplings") := [
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/5/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(0)",
        ("b") := "D^(6)",
        ("couplings") := [
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/6/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(0)",
        ("b") := "D^(7)",
        ("couplings") := [
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/7/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(0)",
        ("b") := "D^(8)",
        ("couplings") := [
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/8/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(0)",
        ("b") := "D^(9)",
        ("couplings") := [
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/9/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(0)",
        ("b") := "D^(10)",
        ("couplings") := [
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/10/couplings/0",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(1)",
        ("b") := "D^(1)",
        ("couplings") := [
          rec(
            ("c") := "D^(0)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/11/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(1)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/11/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/11/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(1)",
        ("b") := "D^(2)",
        ("couplings") := [
          rec(
            ("c") := "D^(1)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/12/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/12/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/12/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(1)",
        ("b") := "D^(3)",
        ("couplings") := [
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/13/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/13/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/13/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(1)",
        ("b") := "D^(4)",
        ("couplings") := [
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/14/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/14/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/14/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(1)",
        ("b") := "D^(5)",
        ("couplings") := [
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/15/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/15/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/15/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(1)",
        ("b") := "D^(6)",
        ("couplings") := [
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/16/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/16/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/16/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(1)",
        ("b") := "D^(7)",
        ("couplings") := [
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/17/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/17/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/17/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(1)",
        ("b") := "D^(8)",
        ("couplings") := [
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/18/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/18/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/18/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(1)",
        ("b") := "D^(9)",
        ("couplings") := [
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/19/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/19/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/19/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(1)",
        ("b") := "D^(10)",
        ("couplings") := [
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/20/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/20/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/20/couplings/2",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(2)",
        ("b") := "D^(2)",
        ("couplings") := [
          rec(
            ("c") := "D^(0)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/21/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(1)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/21/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/21/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/21/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/21/couplings/4",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(2)",
        ("b") := "D^(3)",
        ("couplings") := [
          rec(
            ("c") := "D^(1)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/22/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/22/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/22/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/22/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/22/couplings/4",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(2)",
        ("b") := "D^(4)",
        ("couplings") := [
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/23/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/23/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/23/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/23/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/23/couplings/4",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(2)",
        ("b") := "D^(5)",
        ("couplings") := [
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/24/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/24/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/24/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/24/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/24/couplings/4",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(2)",
        ("b") := "D^(6)",
        ("couplings") := [
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/25/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/25/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/25/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/25/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/25/couplings/4",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(2)",
        ("b") := "D^(7)",
        ("couplings") := [
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/26/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/26/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/26/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/26/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/26/couplings/4",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(2)",
        ("b") := "D^(8)",
        ("couplings") := [
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/27/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/27/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/27/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/27/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/27/couplings/4",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(2)",
        ("b") := "D^(9)",
        ("couplings") := [
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/28/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/28/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/28/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/28/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/28/couplings/4",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(2)",
        ("b") := "D^(10)",
        ("couplings") := [
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/29/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/29/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/29/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/29/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(12)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/29/couplings/4",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(3)",
        ("b") := "D^(3)",
        ("couplings") := [
          rec(
            ("c") := "D^(0)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/30/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(1)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/30/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/30/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/30/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/30/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/30/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/30/couplings/6",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(3)",
        ("b") := "D^(4)",
        ("couplings") := [
          rec(
            ("c") := "D^(1)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/31/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/31/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/31/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/31/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/31/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/31/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/31/couplings/6",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(3)",
        ("b") := "D^(5)",
        ("couplings") := [
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/32/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/32/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/32/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/32/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/32/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/32/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/32/couplings/6",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(3)",
        ("b") := "D^(6)",
        ("couplings") := [
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/33/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/33/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/33/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/33/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/33/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/33/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/33/couplings/6",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(3)",
        ("b") := "D^(7)",
        ("couplings") := [
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/34/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/34/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/34/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/34/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/34/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/34/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/34/couplings/6",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(3)",
        ("b") := "D^(8)",
        ("couplings") := [
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/35/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/35/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/35/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/35/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/35/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/35/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/35/couplings/6",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(3)",
        ("b") := "D^(9)",
        ("couplings") := [
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/36/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/36/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/36/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/36/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/36/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/36/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(12)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/36/couplings/6",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(3)",
        ("b") := "D^(10)",
        ("couplings") := [
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/37/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/37/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/37/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/37/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/37/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(12)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/37/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(13)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/37/couplings/6",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(4)",
        ("b") := "D^(4)",
        ("couplings") := [
          rec(
            ("c") := "D^(0)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/38/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(1)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/38/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/38/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/38/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/38/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/38/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/38/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/38/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/38/couplings/8",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(4)",
        ("b") := "D^(5)",
        ("couplings") := [
          rec(
            ("c") := "D^(1)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/39/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/39/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/39/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/39/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/39/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/39/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/39/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/39/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/39/couplings/8",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(4)",
        ("b") := "D^(6)",
        ("couplings") := [
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/40/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/40/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/40/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/40/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/40/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/40/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/40/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/40/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/40/couplings/8",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(4)",
        ("b") := "D^(7)",
        ("couplings") := [
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/41/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/41/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/41/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/41/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/41/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/41/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/41/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/41/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/41/couplings/8",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(4)",
        ("b") := "D^(8)",
        ("couplings") := [
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/42/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/42/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/42/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/42/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/42/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/42/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/42/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/42/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(12)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/42/couplings/8",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(4)",
        ("b") := "D^(9)",
        ("couplings") := [
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/43/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/43/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/43/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/43/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/43/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/43/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/43/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(12)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/43/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(13)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/43/couplings/8",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(4)",
        ("b") := "D^(10)",
        ("couplings") := [
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/44/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/44/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/44/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/44/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/44/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/44/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(12)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/44/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(13)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/44/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(14)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/44/couplings/8",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(5)",
        ("b") := "D^(5)",
        ("couplings") := [
          rec(
            ("c") := "D^(0)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/45/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(1)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/45/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/45/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/45/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/45/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/45/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/45/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/45/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/45/couplings/8",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/45/couplings/9",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/45/couplings/10",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(5)",
        ("b") := "D^(6)",
        ("couplings") := [
          rec(
            ("c") := "D^(1)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/46/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/46/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/46/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/46/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/46/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/46/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/46/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/46/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/46/couplings/8",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/46/couplings/9",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/46/couplings/10",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(5)",
        ("b") := "D^(7)",
        ("couplings") := [
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/47/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/47/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/47/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/47/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/47/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/47/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/47/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/47/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/47/couplings/8",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/47/couplings/9",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(12)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/47/couplings/10",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(5)",
        ("b") := "D^(8)",
        ("couplings") := [
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/48/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/48/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/48/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/48/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/48/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/48/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/48/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/48/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/48/couplings/8",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(12)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/48/couplings/9",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(13)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/48/couplings/10",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(5)",
        ("b") := "D^(9)",
        ("couplings") := [
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/49/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/49/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/49/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/49/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/49/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/49/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/49/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/49/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(12)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/49/couplings/8",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(13)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/49/couplings/9",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(14)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/49/couplings/10",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(5)",
        ("b") := "D^(10)",
        ("couplings") := [
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/50/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/50/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/50/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/50/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/50/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/50/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/50/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(12)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/50/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(13)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/50/couplings/8",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(14)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/50/couplings/9",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(15)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/50/couplings/10",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(6)",
        ("b") := "D^(6)",
        ("couplings") := [
          rec(
            ("c") := "D^(0)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/51/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(1)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/51/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/51/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/51/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/51/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/51/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/51/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/51/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/51/couplings/8",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/51/couplings/9",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/51/couplings/10",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/51/couplings/11",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(12)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/51/couplings/12",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(6)",
        ("b") := "D^(7)",
        ("couplings") := [
          rec(
            ("c") := "D^(1)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/52/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/52/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/52/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/52/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/52/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/52/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/52/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/52/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/52/couplings/8",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/52/couplings/9",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/52/couplings/10",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(12)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/52/couplings/11",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(13)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/52/couplings/12",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(6)",
        ("b") := "D^(8)",
        ("couplings") := [
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/53/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/53/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/53/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/53/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/53/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/53/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/53/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/53/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/53/couplings/8",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/53/couplings/9",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(12)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/53/couplings/10",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(13)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/53/couplings/11",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(14)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/53/couplings/12",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(6)",
        ("b") := "D^(9)",
        ("couplings") := [
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/54/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/54/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/54/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/54/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/54/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/54/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/54/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/54/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/54/couplings/8",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(12)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/54/couplings/9",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(13)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/54/couplings/10",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(14)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/54/couplings/11",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(15)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/54/couplings/12",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(6)",
        ("b") := "D^(10)",
        ("couplings") := [
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/55/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/55/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/55/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/55/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/55/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/55/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/55/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/55/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(12)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/55/couplings/8",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(13)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/55/couplings/9",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(14)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/55/couplings/10",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(15)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/55/couplings/11",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(16)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/55/couplings/12",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(7)",
        ("b") := "D^(7)",
        ("couplings") := [
          rec(
            ("c") := "D^(0)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/56/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(1)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/56/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/56/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/56/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/56/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/56/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/56/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/56/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/56/couplings/8",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/56/couplings/9",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/56/couplings/10",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/56/couplings/11",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(12)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/56/couplings/12",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(13)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/56/couplings/13",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(14)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/56/couplings/14",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(7)",
        ("b") := "D^(8)",
        ("couplings") := [
          rec(
            ("c") := "D^(1)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/57/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/57/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/57/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/57/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/57/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/57/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/57/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/57/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/57/couplings/8",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/57/couplings/9",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/57/couplings/10",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(12)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/57/couplings/11",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(13)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/57/couplings/12",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(14)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/57/couplings/13",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(15)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/57/couplings/14",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(7)",
        ("b") := "D^(9)",
        ("couplings") := [
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/58/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/58/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/58/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/58/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/58/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/58/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/58/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/58/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/58/couplings/8",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/58/couplings/9",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(12)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/58/couplings/10",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(13)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/58/couplings/11",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(14)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/58/couplings/12",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(15)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/58/couplings/13",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(16)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/58/couplings/14",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(7)",
        ("b") := "D^(10)",
        ("couplings") := [
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/59/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/59/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/59/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/59/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/59/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/59/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/59/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/59/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/59/couplings/8",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(12)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/59/couplings/9",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(13)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/59/couplings/10",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(14)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/59/couplings/11",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(15)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/59/couplings/12",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(16)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/59/couplings/13",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(17)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/59/couplings/14",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(8)",
        ("b") := "D^(8)",
        ("couplings") := [
          rec(
            ("c") := "D^(0)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/60/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(1)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/60/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/60/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/60/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/60/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/60/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/60/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/60/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/60/couplings/8",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/60/couplings/9",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/60/couplings/10",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/60/couplings/11",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(12)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/60/couplings/12",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(13)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/60/couplings/13",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(14)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/60/couplings/14",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(15)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/60/couplings/15",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(16)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/60/couplings/16",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(8)",
        ("b") := "D^(9)",
        ("couplings") := [
          rec(
            ("c") := "D^(1)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/61/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/61/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/61/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/61/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/61/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/61/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/61/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/61/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/61/couplings/8",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/61/couplings/9",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/61/couplings/10",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(12)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/61/couplings/11",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(13)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/61/couplings/12",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(14)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/61/couplings/13",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(15)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/61/couplings/14",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(16)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/61/couplings/15",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(17)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/61/couplings/16",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(8)",
        ("b") := "D^(10)",
        ("couplings") := [
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/62/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/62/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/62/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/62/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/62/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/62/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/62/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/62/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/62/couplings/8",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/62/couplings/9",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(12)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/62/couplings/10",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(13)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/62/couplings/11",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(14)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/62/couplings/12",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(15)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/62/couplings/13",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(16)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/62/couplings/14",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(17)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/62/couplings/15",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(18)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/62/couplings/16",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(9)",
        ("b") := "D^(9)",
        ("couplings") := [
          rec(
            ("c") := "D^(0)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/63/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(1)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/63/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/63/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/63/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/63/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/63/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/63/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/63/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/63/couplings/8",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/63/couplings/9",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/63/couplings/10",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/63/couplings/11",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(12)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/63/couplings/12",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(13)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/63/couplings/13",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(14)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/63/couplings/14",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(15)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/63/couplings/15",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(16)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/63/couplings/16",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(17)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/63/couplings/17",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(18)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/63/couplings/18",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(9)",
        ("b") := "D^(10)",
        ("couplings") := [
          rec(
            ("c") := "D^(1)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/64/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/64/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/64/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/64/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/64/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/64/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/64/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/64/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/64/couplings/8",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/64/couplings/9",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/64/couplings/10",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(12)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/64/couplings/11",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(13)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/64/couplings/12",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(14)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/64/couplings/13",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(15)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/64/couplings/14",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(16)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/64/couplings/15",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(17)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/64/couplings/16",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(18)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/64/couplings/17",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(19)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/64/couplings/18",
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "D^(10)",
        ("b") := "D^(10)",
        ("couplings") := [
          rec(
            ("c") := "D^(0)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/65/couplings/0",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(1)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/65/couplings/1",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(2)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/65/couplings/2",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(3)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/65/couplings/3",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(4)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/65/couplings/4",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(5)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/65/couplings/5",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(6)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/65/couplings/6",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(7)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/65/couplings/7",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(8)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/65/couplings/8",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(9)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/65/couplings/9",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(10)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/65/couplings/10",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(11)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/65/couplings/11",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(12)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/65/couplings/12",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(13)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/65/couplings/13",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(14)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/65/couplings/14",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(15)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/65/couplings/15",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(16)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/65/couplings/16",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(17)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/65/couplings/17",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(18)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/65/couplings/18",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(19)",
            ("kappa") := 1,
            ("phase") := "i",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/65/couplings/19",
            ("separation") := "unique"
          ),
          rec(
            ("c") := "D^(20)",
            ("kappa") := 1,
            ("phase") := "1",
            ("pointer") := "rotation/SO3#/clebsch_gordan/products/65/couplings/20",
            ("separation") := "unique"
          )
        ]
      )
    ],
    ("rules") := [
      "D^(J1) (x) D^(J2) = sum_{J=|J1-J2|}^{J1+J2} D^(J), each J once; the table lists J1 <= J2 <= 10 in the order of volume I's (rotation/SO3, CONVENTIONS.md 10.6)",
      "every coupling is volume I's Condon-Shortley block C by a pointer, with the phase 1 when J1 + J2 - J is even and i when it is odd: <J1 -m1 J2 -m2 | J -M> = (-1)^(J1+J2-J) <J1 m1 J2 m2 | J M> gives (N (x) N) C = (-1)^(J1+J2-J) C N, N = (-1)^m in the row of m and the column of -m, time reversal on the kets (CONVENTIONS.md 31.1 and 37.2)"
    ]
  ),
  ("corepresentation_table") := rec(
    ("characters") := [
      rec(
        ("Cphi") := rec(
          ("f") := "trig",
          ("terms") := [
            rec(
              ("cos") := 1,
              ("harmonic") := rec( ("coefficient") := 0, ("constant") := 0 ),
              ("sin") := 0
            ),
            rec(
              ("cos") := 2,
              ("harmonic") := rec(
                ("coefficient") := 1,
                ("constant") := 0,
                ("index_symbol") := "k",
                ("sum") := rec(
                  ("from") := rec( ("coefficient") := 0, ("constant") := 1 ),
                  ("symbol") := "k",
                  ("to") := rec( ("coefficient") := 1, ("constant") := 0, ("index_symbol") := "J" )
                )
              ),
              ("sin") := 0
            )
          ],
          ("var") := "phi"
        )
      )
    ],
    ("classes") := [ rec( ("component") := "Cphi", ("t0") := [ 0, 1 ], ("t1") := [ 1, 2 ] ) ],
    ("rows") := [ [ "D" ] ]
  ),
  ("corepresentations") := [
    rec(
      ("N") := rec( ("antidiag") := "(-1)^m, m = J, ..., -J", ("form") := "anti-diagonal" ),
      ("case") := "a",
      ("family") := "D",
      ("index") := "J"
    )
  ],
  ("domain") := "continuous",
  ("fusion") := rec(
    ("condition_grammar") := [ "always" ],
    ("corepresentations") := [ "D" ],
    ("index_grammar") := [ "J1", "J2", "J", "|J1-J2|", "J1+J2", "0", "1", "2J", "2J-1" ],
    ("index_symbols") := rec( ("a") := "J1", ("b") := "J2", ("square") := "J" ),
    ("kind") := "family-law",
    ("rules") := [
      rec(
        ("a") := rec( ("corepresentation") := "D", ("index") := "J1" ),
        ("b") := rec( ("corepresentation") := "D", ("index") := "J2" ),
        ("condition") := "always",
        ("terms") := [
          rec(
            ("corepresentation") := "D",
            ("index_range") := rec( ("from") := "|J1-J2|", ("step") := 1, ("symbol") := "J", ("to") := "J1+J2" ),
            ("multiplicity") := 1
          )
        ]
      )
    ]
  ),
  ("group") := rec(
    ("G") := "rotation/SO3#",
    ("abstract_type") := "SO(3) x Z_2",
    ("alternative_names") := [ rec( ("source") := "ChenGuLiuWen2013", ("symbol") := "SO(3) x Z_2^T" ) ],
    ("centralizer") := rec(
      ("normalizer_index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("symbol") := "C_i1'"
    ),
    ("gap_smallgroup_id") := "rotation/SO3#/group/gap_smallgroup_id",
    ("hermann_mauguin") := "infinf1'",
    ("images") := rec(
      ("axial_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/SO3#"
      ),
      ("axial_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/O3#"
      ),
      ("polar_even") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/SO3#"
      ),
      ("polar_odd") := rec(
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("record") := "rotation/O3#"
      )
    ),
    ("magnetic_type") := "II",
    ("normalizer") := rec( ("index") := 2, ("symbol") := "O(3)1'" ),
    ("preimage") := "magnetic-double/2SO3-1p#",
    ("symbol") := "SO(3)1'",
    ("symmetry_number") := "rotation/SO3#/group/symmetry_number"
  ),
  ("invariants") := rec(
    ("bases") := "rotation/SO3#/subduction_basis",
    ("corepresentations") := [
      rec(
        ("case") := "a",
        ("corepresentation") := "D",
        ("index") := "J",
        ("instances") := [
          rec(
            ("J") := 0,
            ("dim") := 1,
            ("hilbert_series") := rec( ("denominator") := [ 1 ], ("numerator") := [ 1 ] )
          ),
          rec(
            ("J") := 1,
            ("dim") := 3,
            ("hilbert_series") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] )
          ),
          rec(
            ("J") := 2,
            ("dim") := 5,
            ("hilbert_series") := rec( ("denominator") := [ 2, 3 ], ("numerator") := [ 1 ] )
          ),
          rec(
            ("J") := 3,
            ("dim") := 7,
            ("hilbert_series") := rec(
              ("denominator") := [ 2, 4, 6, 10 ],
              ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 ]
            )
          ),
          rec(
            ("J") := 4,
            ("dim") := 9,
            ("hilbert_series") := rec(
              ("denominator") := [ 2, 3, 4, 5, 6, 7 ],
              ("numerator") := [ 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1 ]
            )
          )
        ]
      )
    ],
    ("every_rank") := rec( ("electric") := "1 for J = 0", ("electric-toroidal") := "1 for J = 0" ),
    ("multipoles") := [
      rec( ("J") := 0, ("kind") := "electric", ("multiplicity") := 1 ),
      rec( ("J") := 1, ("kind") := "electric", ("multiplicity") := 0 ),
      rec( ("J") := 2, ("kind") := "electric", ("multiplicity") := 0 ),
      rec( ("J") := 3, ("kind") := "electric", ("multiplicity") := 0 ),
      rec( ("J") := 4, ("kind") := "electric", ("multiplicity") := 0 ),
      rec( ("J") := 0, ("kind") := "electric-toroidal", ("multiplicity") := 1 ),
      rec( ("J") := 1, ("kind") := "electric-toroidal", ("multiplicity") := 0 ),
      rec( ("J") := 2, ("kind") := "electric-toroidal", ("multiplicity") := 0 ),
      rec( ("J") := 3, ("kind") := "electric-toroidal", ("multiplicity") := 0 ),
      rec( ("J") := 4, ("kind") := "electric-toroidal", ("multiplicity") := 0 )
    ],
    ("rings") := rec(
      ("axial_even") := "rotation/SO3#/invariants",
      ("axial_odd") := "rotation/O3#/invariants",
      ("polar_even") := "rotation/SO3#/invariants",
      ("polar_odd") := "rotation/O3#/invariants"
    ),
    ("two_vectors") := rec(
      ("counts") := "rotation/O3#/invariants/vector_pairs/1/counts",
      ("kinds") := [ "polar_even", "axial_odd" ],
      ("polynomials") := "rotation/O3#/invariants/vector_pairs/1/polynomials"
    ),
    ("vector_pairs") := [
      rec(
        ("counts") := "rotation/SO3#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_even", "polar_even" ],
        ("polynomials") := "rotation/SO3#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := "rotation/O3#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_even", "polar_odd" ],
        ("polynomials") := "rotation/O3#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/SO3#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_even", "axial_even" ],
        ("polynomials") := "rotation/SO3#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/SO3#/invariants/vector_pairs/0/counts",
        ("kinds") := [ "polar_odd", "polar_odd" ],
        ("polynomials") := "rotation/SO3#/invariants/vector_pairs/0/polynomials"
      ),
      rec(
        ("counts") := "rotation/O3#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_odd", "axial_even" ],
        ("polynomials") := "rotation/O3#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/SO3#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "polar_odd", "axial_odd" ],
        ("polynomials") := "rotation/SO3#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/SO3#/invariants/vector_pairs/2/counts",
        ("kinds") := [ "axial_even", "axial_even" ],
        ("polynomials") := "rotation/SO3#/invariants/vector_pairs/2/polynomials"
      ),
      rec(
        ("counts") := "rotation/O3#/invariants/vector_pairs/1/counts",
        ("kinds") := [ "axial_even", "axial_odd" ],
        ("polynomials") := "rotation/O3#/invariants/vector_pairs/1/polynomials"
      ),
      rec(
        ("counts") := "rotation/SO3#/invariants/vector_pairs/2/counts",
        ("kinds") := [ "axial_odd", "axial_odd" ],
        ("polynomials") := "rotation/SO3#/invariants/vector_pairs/2/polynomials"
      )
    ]
  ),
  ("level_couplings") := rec(
    ("condition_grammar") := [ "always", "K even", "K odd", "K <= 2J", "K > 2J" ],
    ("families") := [
      rec(
        ("case") := "a",
        ("family") := "D",
        ("from") := "0",
        ("index") := "J",
        ("kramers") := false,
        ("rules") := rec(
          ("electric") := [
            rec( ("condition") := "K even, K <= 2J", ("count") := 1 ),
            rec( ("condition") := "K even, K > 2J", ("count") := 0 ),
            rec( ("condition") := "K odd", ("count") := 0 )
          ],
          ("electric-toroidal") := [
            rec( ("condition") := "K even, K <= 2J", ("count") := 1 ),
            rec( ("condition") := "K even, K > 2J", ("count") := 0 ),
            rec( ("condition") := "K odd", ("count") := 0 )
          ],
          ("magnetic") := [
            rec( ("condition") := "K even", ("count") := 0 ),
            rec( ("condition") := "K odd, K <= 2J", ("count") := 1 ),
            rec( ("condition") := "K odd, K > 2J", ("count") := 0 )
          ],
          ("magnetic-toroidal") := [
            rec( ("condition") := "K even", ("count") := 0 ),
            rec( ("condition") := "K odd, K <= 2J", ("count") := 1 ),
            rec( ("condition") := "K odd, K > 2J", ("count") := 0 )
          ]
        )
      )
    ],
    ("file") := "data/level_couplings/SO3-1p.json.gz",
    ("levels") := [
      rec(
        ("alias") := "S",
        ("case") := "a",
        ("dimension") := 1,
        ("index") := "0",
        ("kramers") := false,
        ("level") := "D",
        ("operators") := rec(
          ("even") := [ rec( ("corepresentation") := "D", ("index") := "0", ("multiplicity") := 1 ) ],
          ("odd") := []
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ),
          ("g_matrix_rank") := 0,
          ("operator_span") := 0,
          ("splits_first_order") := rec( )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 0, 0, 0 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 0, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 0, 0, 0, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 0, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [], ("numerator") := [ 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [ 1 ] ),
          ("magnetic") := rec( ("denominator") := [], ("numerator") := [] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [] )
        )
      ),
      rec(
        ("alias") := "P",
        ("case") := "a",
        ("dimension") := 3,
        ("index") := "1",
        ("kramers") := false,
        ("level") := "D",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "D", ("index") := "0", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := "2", ("multiplicity") := 1 )
          ],
          ("odd") := [ rec( ("corepresentation") := "D", ("index") := "1", ("multiplicity") := 1 ) ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 3,
          ("splits_first_order") := rec(
            ("electric") := [ 2 ],
            ("electric-toroidal") := [ 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 1 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 0 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 0 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 0, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 0, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [], ("numerator") := [ 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [ 1, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [], ("numerator") := [ 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [ 0, 1 ] )
        )
      ),
      rec(
        ("alias") := "D",
        ("case") := "a",
        ("dimension") := 5,
        ("index") := "2",
        ("kramers") := false,
        ("level") := "D",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "D", ("index") := "0", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := "2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := "4", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "D", ("index") := "1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := "3", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 3,
          ("splits_first_order") := rec(
            ("electric") := [ 2 ],
            ("electric-toroidal") := [ 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 1 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [], ("numerator") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [], ("numerator") := [ 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [ 0, 1, 0, 1 ] )
        )
      ),
      rec(
        ("alias") := "F",
        ("case") := "a",
        ("dimension") := 7,
        ("index") := "3",
        ("kramers") := false,
        ("level") := "D",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "D", ("index") := "0", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := "2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := "4", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := "6", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "D", ("index") := "1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := "3", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := "5", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 3,
          ("splits_first_order") := rec(
            ("electric") := [ 2 ],
            ("electric-toroidal") := [ 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 1 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [], ("numerator") := [ 1, 0, 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [ 1, 0, 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [], ("numerator") := [ 0, 1, 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [ 0, 1, 0, 1, 0, 1 ] )
        )
      ),
      rec(
        ("alias") := "G",
        ("case") := "a",
        ("dimension") := 9,
        ("index") := "4",
        ("kramers") := false,
        ("level") := "D",
        ("operators") := rec(
          ("even") := [
            rec( ("corepresentation") := "D", ("index") := "0", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := "2", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := "4", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := "6", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := "8", ("multiplicity") := 1 )
          ],
          ("odd") := [
            rec( ("corepresentation") := "D", ("index") := "1", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := "3", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := "5", ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := "7", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := rec( ("even") := 2, ("odd") := 1 ),
          ("g_matrix_rank") := 3,
          ("operator_span") := 3,
          ("splits_first_order") := rec(
            ("electric") := [ 2 ],
            ("electric-toroidal") := [ 2 ],
            ("magnetic") := [ 1 ],
            ("magnetic-toroidal") := [ 1 ]
          )
        ),
        ("rows") := rec(
          ("electric") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("count") := [ 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("count") := [ 0, 1, 0, 1, 0 ] ),
          ("magnetic-toroidal") := rec( ("count") := [ 0, 1, 0, 1, 0 ] )
        ),
        ("series") := rec(
          ("electric") := rec( ("denominator") := [], ("numerator") := [ 1, 0, 1, 0, 1, 0, 1, 0, 1 ] ),
          ("electric-toroidal") := rec( ("denominator") := [], ("numerator") := [ 1, 0, 1, 0, 1, 0, 1, 0, 1 ] ),
          ("magnetic") := rec( ("denominator") := [], ("numerator") := [ 0, 1, 0, 1, 0, 1, 0, 1 ] ),
          ("magnetic-toroidal") := rec( ("denominator") := [], ("numerator") := [ 0, 1, 0, 1, 0, 1, 0, 1 ] )
        )
      )
    ],
    ("symbols") := rec( ("index") := "J", ("rank") := "K" )
  ),
  ("schema") := "point-group-atlas/magnetic/group-continuous/1",
  ("subduction_corepresentations") := rec(
    ("J_max") := 6,
    ("g") := [
      [ rec( ("corepresentation") := "D", ("index") := 0, ("multiplicity") := 1 ) ],
      [ rec( ("corepresentation") := "D", ("index") := 1, ("multiplicity") := 1 ) ],
      [ rec( ("corepresentation") := "D", ("index") := 2, ("multiplicity") := 1 ) ],
      [ rec( ("corepresentation") := "D", ("index") := 3, ("multiplicity") := 1 ) ],
      [ rec( ("corepresentation") := "D", ("index") := 4, ("multiplicity") := 1 ) ],
      [ rec( ("corepresentation") := "D", ("index") := 5, ("multiplicity") := 1 ) ],
      [ rec( ("corepresentation") := "D", ("index") := 6, ("multiplicity") := 1 ) ]
    ],
    ("rule") := "D^(J,p) | SO(3)1' = D^(J)   [independent of p]",
    ("u") := [
      [ rec( ("corepresentation") := "D", ("index") := 0, ("multiplicity") := 1 ) ],
      [ rec( ("corepresentation") := "D", ("index") := 1, ("multiplicity") := 1 ) ],
      [ rec( ("corepresentation") := "D", ("index") := 2, ("multiplicity") := 1 ) ],
      [ rec( ("corepresentation") := "D", ("index") := 3, ("multiplicity") := 1 ) ],
      [ rec( ("corepresentation") := "D", ("index") := 4, ("multiplicity") := 1 ) ],
      [ rec( ("corepresentation") := "D", ("index") := 5, ("multiplicity") := 1 ) ],
      [ rec( ("corepresentation") := "D", ("index") := 6, ("multiplicity") := 1 ) ]
    ]
  ),
  ("subduction_o3") := "rotation/SO3#/subduction_o3",
  ("subgroup_classes") := rec(
    ("classes") := "rotation/SO3#/subgroup_classes",
    ("continuous") := [
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("record") := "rotation/Cinf#",
        ("symbol") := "C_inf"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("record") := "magnetic/Cinf-1p#",
        ("symbol") := "C_inf1'"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("record") := "rotation/Dinf#",
        ("symbol") := "D_inf"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("record") := "magnetic/Dinf-1p#",
        ("symbol") := "D_inf1'"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("record") := "magnetic/Dinf-Cinf#",
        ("symbol") := "D_inf(C_inf)"
      ),
      rec(
        ("centralizer") := "C_11'",
        ("class_size") := 1,
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "SO(3)1'",
        ("order") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("record") := "rotation/SO3#",
        ("symbol") := "SO(3)"
      )
    ],
    ("edges") := [
      rec( ("lower") := "Cinf", ("upper") := "Cinf-1p" ),
      rec( ("lower") := "Cinf", ("upper") := "Dinf" ),
      rec( ("lower") := "Cinf-1p", ("upper") := "Dinf-1p" ),
      rec( ("lower") := "Dinf", ("upper") := "Dinf-1p" ),
      rec( ("lower") := "Dinf-Cinf", ("upper") := "Dinf-1p" ),
      rec( ("lower") := "Cinf", ("upper") := "Dinf-Cinf" ),
      rec( ("lower") := "Dinf", ("upper") := "SO3" ),
      rec( ("lower") := "Dinf-1p", ("upper") := "SO3-1p" ),
      rec( ("lower") := "SO3", ("upper") := "SO3-1p" )
    ],
    ("finite") := [
      rec(
        ("centralizer") := "SO(3)1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 1, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := true,
        ("normalizer") := "SO(3)1'",
        ("order") := 1,
        ("record") := "rotation/C1#",
        ("symbol") := "C_1"
      ),
      rec(
        ("centralizer") := "SO(3)1'",
        ("class_size") := 1,
        ("group") := rec( ("N") := 1, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := true,
        ("normalizer") := "SO(3)1'",
        ("order") := 2,
        ("record") := "magnetic/C1-1p#",
        ("symbol") := "C_11'"
      ),
      rec(
        ("centralizer") := "D_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 2,
        ("record") := "rotation/C2#",
        ("symbol") := "C_2"
      ),
      rec(
        ("centralizer") := "D_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 4,
        ("record") := "magnetic/C2-1p#",
        ("symbol") := "C_21'"
      ),
      rec(
        ("centralizer") := "D_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Cn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 2,
        ("record") := "magnetic/C2-C1#",
        ("symbol") := "C_2(C_1)",
        ("unitary") := rec( ("N") := 1, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 3, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 3,
        ("record") := "rotation/C3#",
        ("symbol") := "C_3"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 3, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 6,
        ("record") := "magnetic/C3-1p#",
        ("symbol") := "C_31'"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 4,
        ("record") := "rotation/C4#",
        ("symbol") := "C_4"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 8,
        ("record") := "magnetic/C4-1p#",
        ("symbol") := "C_41'"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Cn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 4,
        ("record") := "magnetic/C4-C2#",
        ("symbol") := "C_4(C_2)",
        ("unitary") := rec( ("N") := 2, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 5, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 5,
        ("record") := "rotation/C5#",
        ("symbol") := "C_5"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 5, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 10,
        ("record") := "magnetic/C5-1p#",
        ("symbol") := "C_51'"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 6,
        ("record") := "rotation/C6#",
        ("symbol") := "C_6"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 12,
        ("record") := "magnetic/C6-1p#",
        ("symbol") := "C_61'"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Cn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 6,
        ("record") := "magnetic/C6-C3#",
        ("symbol") := "C_6(C_3)",
        ("unitary") := rec( ("N") := 3, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 7, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 7,
        ("record") := "rotation/C7#",
        ("symbol") := "C_7"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 7, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 14,
        ("record") := "magnetic/C7-1p#",
        ("symbol") := "C_71'"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 8,
        ("record") := "rotation/C8#",
        ("symbol") := "C_8"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 16,
        ("record") := "magnetic/C8-1p#",
        ("symbol") := "C_81'"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Cn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 8,
        ("record") := "magnetic/C8-C4#",
        ("symbol") := "C_8(C_4)",
        ("unitary") := rec( ("N") := 4, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 9, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 9,
        ("record") := "rotation/C9#",
        ("symbol") := "C_9"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 9, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 18,
        ("record") := "magnetic/C9-1p#",
        ("symbol") := "C_91'"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 10,
        ("record") := "rotation/C10#",
        ("symbol") := "C_10"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 20,
        ("record") := "magnetic/C10-1p#",
        ("symbol") := "C_101'"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Cn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 10,
        ("record") := "magnetic/C10-C5#",
        ("symbol") := "C_10(C_5)",
        ("unitary") := rec( ("N") := 5, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 11, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 11,
        ("record") := "rotation/C11#",
        ("symbol") := "C_11"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 11, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 22,
        ("record") := "magnetic/C11-1p#",
        ("symbol") := "C_111'"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Cn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 12,
        ("record") := "rotation/C12#",
        ("symbol") := "C_12"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Cn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 24,
        ("record") := "magnetic/C12-1p#",
        ("symbol") := "C_121'"
      ),
      rec(
        ("centralizer") := "C_inf1'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Cn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_inf1'",
        ("order") := 12,
        ("record") := "magnetic/C12-C6#",
        ("symbol") := "C_12(C_6)",
        ("unitary") := rec( ("N") := 6, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "D_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Dn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "O1'",
        ("order") := 4,
        ("record") := "rotation/D2#",
        ("symbol") := "D_2"
      ),
      rec(
        ("centralizer") := "D_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Dn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "O1'",
        ("order") := 8,
        ("record") := "magnetic/D2-1p#",
        ("symbol") := "D_21'"
      ),
      rec(
        ("centralizer") := "D_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 2, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_41'",
        ("order") := 4,
        ("record") := "magnetic/D2-C2#",
        ("symbol") := "D_2(C_2)",
        ("unitary") := rec( ("N") := 2, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 3, ("family") := "Dn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_61'",
        ("order") := 6,
        ("record") := "rotation/D3#",
        ("symbol") := "D_3"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 3, ("family") := "Dn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_61'",
        ("order") := 12,
        ("record") := "magnetic/D3-1p#",
        ("symbol") := "D_31'"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 3, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_61'",
        ("order") := 6,
        ("record") := "magnetic/D3-C3#",
        ("symbol") := "D_3(C_3)",
        ("unitary") := rec( ("N") := 3, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Dn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_81'",
        ("order") := 8,
        ("record") := "rotation/D4#",
        ("symbol") := "D_4"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Dn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_81'",
        ("order") := 16,
        ("record") := "magnetic/D4-1p#",
        ("symbol") := "D_41'"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_81'",
        ("order") := 8,
        ("record") := "magnetic/D4-C4#",
        ("symbol") := "D_4(C_4)",
        ("unitary") := rec( ("N") := 4, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 4, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_41'",
        ("order") := 8,
        ("record") := "magnetic/D4-D2#",
        ("symbol") := "D_4(D_2)",
        ("unitary") := rec( ("N") := 2, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 5, ("family") := "Dn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_101'",
        ("order") := 10,
        ("record") := "rotation/D5#",
        ("symbol") := "D_5"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 5, ("family") := "Dn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_101'",
        ("order") := 20,
        ("record") := "magnetic/D5-1p#",
        ("symbol") := "D_51'"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 5, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_101'",
        ("order") := 10,
        ("record") := "magnetic/D5-C5#",
        ("symbol") := "D_5(C_5)",
        ("unitary") := rec( ("N") := 5, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Dn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_121'",
        ("order") := 12,
        ("record") := "rotation/D6#",
        ("symbol") := "D_6"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Dn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_121'",
        ("order") := 24,
        ("record") := "magnetic/D6-1p#",
        ("symbol") := "D_61'"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_121'",
        ("order") := 12,
        ("record") := "magnetic/D6-C6#",
        ("symbol") := "D_6(C_6)",
        ("unitary") := rec( ("N") := 6, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 6, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_61'",
        ("order") := 12,
        ("record") := "magnetic/D6-D3#",
        ("symbol") := "D_6(D_3)",
        ("unitary") := rec( ("N") := 3, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 7, ("family") := "Dn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_141'",
        ("order") := 14,
        ("record") := "rotation/D7#",
        ("symbol") := "D_7"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 7, ("family") := "Dn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_141'",
        ("order") := 28,
        ("record") := "magnetic/D7-1p#",
        ("symbol") := "D_71'"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 7, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_141'",
        ("order") := 14,
        ("record") := "magnetic/D7-C7#",
        ("symbol") := "D_7(C_7)",
        ("unitary") := rec( ("N") := 7, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Dn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_161'",
        ("order") := 16,
        ("record") := "rotation/D8#",
        ("symbol") := "D_8"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Dn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_161'",
        ("order") := 32,
        ("record") := "magnetic/D8-1p#",
        ("symbol") := "D_81'"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_161'",
        ("order") := 16,
        ("record") := "magnetic/D8-C8#",
        ("symbol") := "D_8(C_8)",
        ("unitary") := rec( ("N") := 8, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 8, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_81'",
        ("order") := 16,
        ("record") := "magnetic/D8-D4#",
        ("symbol") := "D_8(D_4)",
        ("unitary") := rec( ("N") := 4, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 9, ("family") := "Dn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_181'",
        ("order") := 18,
        ("record") := "rotation/D9#",
        ("symbol") := "D_9"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 9, ("family") := "Dn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_181'",
        ("order") := 36,
        ("record") := "magnetic/D9-1p#",
        ("symbol") := "D_91'"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 9, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_181'",
        ("order") := 18,
        ("record") := "magnetic/D9-C9#",
        ("symbol") := "D_9(C_9)",
        ("unitary") := rec( ("N") := 9, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Dn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_201'",
        ("order") := 20,
        ("record") := "rotation/D10#",
        ("symbol") := "D_10"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Dn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_201'",
        ("order") := 40,
        ("record") := "magnetic/D10-1p#",
        ("symbol") := "D_101'"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_201'",
        ("order") := 20,
        ("record") := "magnetic/D10-C10#",
        ("symbol") := "D_10(C_10)",
        ("unitary") := rec( ("N") := 10, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 10, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_101'",
        ("order") := 20,
        ("record") := "magnetic/D10-D5#",
        ("symbol") := "D_10(D_5)",
        ("unitary") := rec( ("N") := 5, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 11, ("family") := "Dn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_221'",
        ("order") := 22,
        ("record") := "rotation/D11#",
        ("symbol") := "D_11"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 11, ("family") := "Dn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_221'",
        ("order") := 44,
        ("record") := "magnetic/D11-1p#",
        ("symbol") := "D_111'"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 11, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_221'",
        ("order") := 22,
        ("record") := "magnetic/D11-C11#",
        ("symbol") := "D_11(C_11)",
        ("unitary") := rec( ("N") := 11, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Dn" ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "D_241'",
        ("order") := 24,
        ("record") := "rotation/D12#",
        ("symbol") := "D_12"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Dn" ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "D_241'",
        ("order") := 48,
        ("record") := "magnetic/D12-1p#",
        ("symbol") := "D_121'"
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_241'",
        ("order") := 24,
        ("record") := "magnetic/D12-C12#",
        ("symbol") := "D_12(C_12)",
        ("unitary") := rec( ("N") := 12, ("family") := "Cn" )
      ),
      rec(
        ("centralizer") := "C_21'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("group") := rec( ("N") := 12, ("family") := "Dn" ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "D_121'",
        ("order") := 24,
        ("record") := "magnetic/D12-D6#",
        ("symbol") := "D_12(D_6)",
        ("unitary") := rec( ("N") := 6, ("family") := "Dn" )
      ),
      rec(
        ("centralizer") := "C_11'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "O1'",
        ("order") := 12,
        ("record") := "rotation/T#",
        ("symbol") := "T"
      ),
      rec(
        ("centralizer") := "C_11'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "O1'",
        ("order") := 24,
        ("record") := "magnetic/T-1p#",
        ("symbol") := "T1'"
      ),
      rec(
        ("centralizer") := "C_11'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "O1'",
        ("order") := 24,
        ("record") := "rotation/O#",
        ("symbol") := "O"
      ),
      rec(
        ("centralizer") := "C_11'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "O1'",
        ("order") := 48,
        ("record") := "magnetic/O-1p#",
        ("symbol") := "O1'"
      ),
      rec(
        ("centralizer") := "C_11'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("magnetic_type") := "III",
        ("normal") := false,
        ("normalizer") := "O1'",
        ("order") := 24,
        ("record") := "magnetic/O-T#",
        ("symbol") := "O(T)"
      ),
      rec(
        ("centralizer") := "C_11'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("magnetic_type") := "I",
        ("normal") := false,
        ("normalizer") := "I1'",
        ("order") := 60,
        ("record") := "rotation/I#",
        ("symbol") := "I"
      ),
      rec(
        ("centralizer") := "C_11'",
        ("class_size") := rec( ("reason") := "continuous-group", ("value") := fail ),
        ("magnetic_type") := "II",
        ("normal") := false,
        ("normalizer") := "I1'",
        ("order") := 120,
        ("record") := "magnetic/I-1p#",
        ("symbol") := "I1'"
      )
    ]
  ),
  ("symmetrized_powers") := [
    rec(
      ("antisymmetrized_square") := [
        rec(
          ("corepresentation") := "D",
          ("index_range") := rec( ("from") := "1", ("step") := 2, ("symbol") := "K", ("to") := "2J-1" ),
          ("multiplicity") := 1
        )
      ],
      ("corepresentation") := "D",
      ("cubes") := [
        rec(
          ("J") := 0,
          ("terms") := [ rec( ("corepresentation") := "D", ("index") := 0, ("multiplicity") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("terms") := [
            rec( ("corepresentation") := "D", ("index") := 1, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := 3, ("multiplicity") := 1 )
          ]
        ),
        rec(
          ("J") := 2,
          ("terms") := [
            rec( ("corepresentation") := "D", ("index") := 0, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := 2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := 3, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := 4, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := 6, ("multiplicity") := 1 )
          ]
        ),
        rec(
          ("J") := 3,
          ("terms") := [
            rec( ("corepresentation") := "D", ("index") := 1, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := 3, ("multiplicity") := 2 ),
            rec( ("corepresentation") := "D", ("index") := 4, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := 5, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := 6, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := 7, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := 9, ("multiplicity") := 1 )
          ]
        ),
        rec(
          ("J") := 4,
          ("terms") := [
            rec( ("corepresentation") := "D", ("index") := 0, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := 2, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := 3, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := 4, ("multiplicity") := 2 ),
            rec( ("corepresentation") := "D", ("index") := 5, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := 6, ("multiplicity") := 2 ),
            rec( ("corepresentation") := "D", ("index") := 7, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := 8, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := 9, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := 10, ("multiplicity") := 1 ),
            rec( ("corepresentation") := "D", ("index") := 12, ("multiplicity") := 1 )
          ]
        )
      ],
      ("index") := "J",
      ("symmetrized_cube") := [
        rec(
          ("corepresentation") := "D",
          ("index_range") := rec( ("from") := "0", ("step") := 1, ("symbol") := "K", ("to") := "3J" ),
          ("multiplicity") := "the coefficient of t^(3J-K) in (1-t^(2J+1))(1-t^(2J+2))(1-t^(2J+3))/((1-t^2)(1-t^3))"
        )
      ],
      ("symmetrized_square") := [
        rec(
          ("corepresentation") := "D",
          ("index_range") := rec( ("from") := "0", ("step") := 2, ("symbol") := "K", ("to") := "2J" ),
          ("multiplicity") := 1
        )
      ]
    )
  ],
  ("unitary_irreps") := "rotation/SO3#/character_functions/irrep_families",
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 2, ("3,1") := 0 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 1, ("2,1") := 0, ("2,2") := 2, ("3,1") := 1 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 0, ("1,3") := 1, ("2,1") := 0, ("2,2") := 2, ("3,1") := 1 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 0, ("1,2") := 0, ("1,3") := 0, ("2,1") := 0, ("2,2") := 2, ("3,1") := 0 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "0",
      ("level") := "D",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 2, ("1,3") := 1, ("2,1") := 1, ("2,2") := 5, ("3,1") := 1 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 2, ("1,3") := 3, ("2,1") := 2, ("2,2") := 5, ("3,1") := 3 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 2, ("1,3") := 3, ("2,1") := 2, ("2,2") := 5, ("3,1") := 3 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 1, ("2,1") := 2, ("2,2") := 5, ("3,1") := 1 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "1",
      ("level") := "D",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "2",
      ("level") := "D",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 1, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 1, 1, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "3",
      ("level") := "D",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1, 0, 1, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 1, 1, 1, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1, 0, 1, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 1, 1, 1, 1, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 3, ("1,3") := 2, ("2,1") := 1, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "axial_odd", "polar_even" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "axial_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 3, ("1,3") := 4, ("2,1") := 3, ("2,2") := 6, ("3,1") := 4 ),
          ("vectors") := [ "polar_odd", "axial_odd" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 1, ("1,2") := 1, ("1,3") := 2, ("2,1") := 3, ("2,2") := 6, ("3,1") := 2 ),
          ("vectors") := [ "polar_even", "polar_odd" ]
        )
      ],
      ("index") := "4",
      ("level") := "D",
      ("series") := rec(
        ("axial_even") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1, 0, 1, 0, 1, 0, 1 ] ),
        ("axial_odd") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 1, 1, 1, 1, 1, 1, 1 ] ),
        ("polar_even") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 0, 1, 0, 1, 0, 1, 0, 1 ] ),
        ("polar_odd") := rec( ("denominator") := [ 2 ], ("numerator") := [ 1, 1, 1, 1, 1, 1, 1, 1, 1 ] )
      )
    )
  ]
);
