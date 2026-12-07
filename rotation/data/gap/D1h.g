# D1h (D_1h): data/json/D1h.json as a GAP record.
# Matrices act on row vectors and a product applies its left factor first (CONVENTIONS.md, section 4.3, for column vectors).
o3t := rec(
  ("cartesian_tensors") := rec(
    ("functions") := [
      rec(
        ("J") := 0,
        ("irreps") := [ "A1p" ],
        ("kind") := "polar",
        ("name") := "s",
        ("poly") := rec( ("0,0,0") := 1 ),
        ("set") := "s",
        ("single_irrep") := true,
        ("space") := "polar-0"
      ),
      rec(
        ("J") := 1,
        ("irreps") := [ "A1p" ],
        ("kind") := "polar",
        ("name") := "p_x",
        ("poly") := rec( ("1,0,0") := 1 ),
        ("set") := "p",
        ("single_irrep") := true,
        ("space") := "polar-1"
      ),
      rec(
        ("J") := 1,
        ("irreps") := [ "A2p" ],
        ("kind") := "polar",
        ("name") := "p_y",
        ("poly") := rec( ("0,1,0") := 1 ),
        ("set") := "p",
        ("single_irrep") := true,
        ("space") := "polar-1"
      ),
      rec(
        ("J") := 1,
        ("irreps") := [ "A2pp" ],
        ("kind") := "polar",
        ("name") := "p_z",
        ("poly") := rec( ("0,0,1") := 1 ),
        ("set") := "p",
        ("single_irrep") := true,
        ("space") := "polar-1"
      ),
      rec(
        ("J") := 2,
        ("irreps") := [ "A1p" ],
        ("kind") := "polar",
        ("name") := "d_z2",
        ("poly") := rec( ("0,0,2") := 2, ("0,2,0") := -1, ("2,0,0") := -1 ),
        ("set") := "d",
        ("single_irrep") := true,
        ("space") := "polar-2"
      ),
      rec(
        ("J") := 2,
        ("irreps") := [ "A1p" ],
        ("kind") := "polar",
        ("name") := "d_x2-y2",
        ("poly") := rec( ("0,2,0") := -1, ("2,0,0") := 1 ),
        ("set") := "d",
        ("single_irrep") := true,
        ("space") := "polar-2"
      ),
      rec(
        ("J") := 2,
        ("irreps") := [ "A2p" ],
        ("kind") := "polar",
        ("name") := "d_xy",
        ("poly") := rec( ("1,1,0") := 1 ),
        ("set") := "d",
        ("single_irrep") := true,
        ("space") := "polar-2"
      ),
      rec(
        ("J") := 2,
        ("irreps") := [ "A1pp" ],
        ("kind") := "polar",
        ("name") := "d_yz",
        ("poly") := rec( ("0,1,1") := 1 ),
        ("set") := "d",
        ("single_irrep") := true,
        ("space") := "polar-2"
      ),
      rec(
        ("J") := 2,
        ("irreps") := [ "A2pp" ],
        ("kind") := "polar",
        ("name") := "d_zx",
        ("poly") := rec( ("1,0,1") := 1 ),
        ("set") := "d",
        ("single_irrep") := true,
        ("space") := "polar-2"
      ),
      rec(
        ("J") := 3,
        ("irreps") := [ "A2pp" ],
        ("kind") := "polar",
        ("name") := "f_z3",
        ("poly") := rec( ("0,0,3") := 2, ("0,2,1") := -3, ("2,0,1") := -3 ),
        ("set") := "f",
        ("single_irrep") := true,
        ("space") := "polar-3"
      ),
      rec(
        ("J") := 3,
        ("irreps") := [ "A1p" ],
        ("kind") := "polar",
        ("name") := "f_xz2",
        ("poly") := rec( ("1,0,2") := 4, ("1,2,0") := -1, ("3,0,0") := -1 ),
        ("set") := "f",
        ("single_irrep") := true,
        ("space") := "polar-3"
      ),
      rec(
        ("J") := 3,
        ("irreps") := [ "A2p" ],
        ("kind") := "polar",
        ("name") := "f_yz2",
        ("poly") := rec( ("0,1,2") := 4, ("0,3,0") := -1, ("2,1,0") := -1 ),
        ("set") := "f",
        ("single_irrep") := true,
        ("space") := "polar-3"
      ),
      rec(
        ("J") := 3,
        ("irreps") := [ "A2pp" ],
        ("kind") := "polar",
        ("name") := "f_z(x2-y2)",
        ("poly") := rec( ("0,2,1") := -1, ("2,0,1") := 1 ),
        ("set") := "f",
        ("single_irrep") := true,
        ("space") := "polar-3"
      ),
      rec(
        ("J") := 3,
        ("irreps") := [ "A1pp" ],
        ("kind") := "polar",
        ("name") := "f_xyz",
        ("poly") := rec( ("1,1,1") := 1 ),
        ("set") := "f",
        ("single_irrep") := true,
        ("space") := "polar-3"
      ),
      rec(
        ("J") := 3,
        ("irreps") := [ "A1p" ],
        ("kind") := "polar",
        ("name") := "f_x(x2-3y2)",
        ("poly") := rec( ("1,2,0") := -3, ("3,0,0") := 1 ),
        ("set") := "f",
        ("single_irrep") := true,
        ("space") := "polar-3"
      ),
      rec(
        ("J") := 3,
        ("irreps") := [ "A2p" ],
        ("kind") := "polar",
        ("name") := "f_y(3x2-y2)",
        ("poly") := rec( ("0,3,0") := -1, ("2,1,0") := 3 ),
        ("set") := "f",
        ("single_irrep") := true,
        ("space") := "polar-3"
      ),
      rec(
        ("J") := 1,
        ("irreps") := [ "A1pp" ],
        ("kind") := "axial",
        ("name") := "R_x",
        ("poly") := rec( ("1,0,0") := 1 ),
        ("set") := "axial",
        ("single_irrep") := true,
        ("space") := "axial-1"
      ),
      rec(
        ("J") := 1,
        ("irreps") := [ "A2pp" ],
        ("kind") := "axial",
        ("name") := "R_y",
        ("poly") := rec( ("0,1,0") := 1 ),
        ("set") := "axial",
        ("single_irrep") := true,
        ("space") := "axial-1"
      ),
      rec(
        ("J") := 1,
        ("irreps") := [ "A2p" ],
        ("kind") := "axial",
        ("name") := "R_z",
        ("poly") := rec( ("0,0,1") := 1 ),
        ("set") := "axial",
        ("single_irrep") := true,
        ("space") := "axial-1"
      )
    ],
    ("spaces") := [
      rec(
        ("blocks") := [
          rec(
            ("basis") := [ rec( ("0,0,0") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q",
            ("irrep") := "A1p",
            ("multiplicity") := 1
          )
        ],
        ("dim") := 1,
        ("harmonic_dim") := 1,
        ("id") := "polar-0",
        ("kind") := "polar",
        ("multiplicities") := rec( ("A1p") := 1 ),
        ("rank") := 0
      ),
      rec(
        ("blocks") := [
          rec(
            ("basis") := [ rec( ("1,0,0") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q",
            ("irrep") := "A1p",
            ("multiplicity") := 1
          ),
          rec(
            ("basis") := [ rec( ("0,1,0") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q",
            ("irrep") := "A2p",
            ("multiplicity") := 1
          ),
          rec(
            ("basis") := [ rec( ("0,0,1") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q",
            ("irrep") := "A2pp",
            ("multiplicity") := 1
          )
        ],
        ("dim") := 3,
        ("harmonic_dim") := 3,
        ("id") := "polar-1",
        ("kind") := "polar",
        ("multiplicities") := rec( ("A1p") := 1, ("A2p") := 1, ("A2pp") := 1 ),
        ("rank") := 1
      ),
      rec(
        ("blocks") := [
          rec(
            ("basis") := [ rec( ("2,0,0") := 1 ), rec( ("0,2,0") := 1 ), rec( ("0,0,2") := 1 ) ],
            ("dim") := 3,
            ("field") := "Q",
            ("irrep") := "A1p",
            ("multiplicity") := 3
          ),
          rec(
            ("basis") := [ rec( ("1,1,0") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q",
            ("irrep") := "A2p",
            ("multiplicity") := 1
          ),
          rec(
            ("basis") := [ rec( ("0,1,1") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q",
            ("irrep") := "A1pp",
            ("multiplicity") := 1
          ),
          rec(
            ("basis") := [ rec( ("1,0,1") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q",
            ("irrep") := "A2pp",
            ("multiplicity") := 1
          )
        ],
        ("dim") := 6,
        ("harmonic_dim") := 5,
        ("id") := "polar-2",
        ("kind") := "polar",
        ("multiplicities") := rec( ("A1p") := 3, ("A1pp") := 1, ("A2p") := 1, ("A2pp") := 1 ),
        ("rank") := 2
      ),
      rec(
        ("blocks") := [
          rec(
            ("basis") := [ rec( ("3,0,0") := 1 ), rec( ("1,2,0") := 1 ), rec( ("1,0,2") := 1 ) ],
            ("dim") := 3,
            ("field") := "Q",
            ("irrep") := "A1p",
            ("multiplicity") := 3
          ),
          rec(
            ("basis") := [ rec( ("2,1,0") := 1 ), rec( ("0,3,0") := 1 ), rec( ("0,1,2") := 1 ) ],
            ("dim") := 3,
            ("field") := "Q",
            ("irrep") := "A2p",
            ("multiplicity") := 3
          ),
          rec(
            ("basis") := [ rec( ("1,1,1") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q",
            ("irrep") := "A1pp",
            ("multiplicity") := 1
          ),
          rec(
            ("basis") := [ rec( ("2,0,1") := 1 ), rec( ("0,2,1") := 1 ), rec( ("0,0,3") := 1 ) ],
            ("dim") := 3,
            ("field") := "Q",
            ("irrep") := "A2pp",
            ("multiplicity") := 3
          )
        ],
        ("dim") := 10,
        ("harmonic_dim") := 7,
        ("id") := "polar-3",
        ("kind") := "polar",
        ("multiplicities") := rec( ("A1p") := 3, ("A1pp") := 1, ("A2p") := 3, ("A2pp") := 3 ),
        ("rank") := 3
      ),
      rec(
        ("blocks") := [
          rec(
            ("basis") := [
              rec( ("4,0,0") := 1 ),
              rec( ("2,2,0") := 1 ),
              rec( ("2,0,2") := 1 ),
              rec( ("0,4,0") := 1 ),
              rec( ("0,2,2") := 1 ),
              rec( ("0,0,4") := 1 )
            ],
            ("dim") := 6,
            ("field") := "Q",
            ("irrep") := "A1p",
            ("multiplicity") := 6
          ),
          rec(
            ("basis") := [ rec( ("3,1,0") := 1 ), rec( ("1,3,0") := 1 ), rec( ("1,1,2") := 1 ) ],
            ("dim") := 3,
            ("field") := "Q",
            ("irrep") := "A2p",
            ("multiplicity") := 3
          ),
          rec(
            ("basis") := [ rec( ("2,1,1") := 1 ), rec( ("0,3,1") := 1 ), rec( ("0,1,3") := 1 ) ],
            ("dim") := 3,
            ("field") := "Q",
            ("irrep") := "A1pp",
            ("multiplicity") := 3
          ),
          rec(
            ("basis") := [ rec( ("3,0,1") := 1 ), rec( ("1,2,1") := 1 ), rec( ("1,0,3") := 1 ) ],
            ("dim") := 3,
            ("field") := "Q",
            ("irrep") := "A2pp",
            ("multiplicity") := 3
          )
        ],
        ("dim") := 15,
        ("harmonic_dim") := 9,
        ("id") := "polar-4",
        ("kind") := "polar",
        ("multiplicities") := rec( ("A1p") := 6, ("A1pp") := 3, ("A2p") := 3, ("A2pp") := 3 ),
        ("rank") := 4
      ),
      rec(
        ("blocks") := [
          rec(
            ("basis") := [ rec( ("0,0,1") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q",
            ("irrep") := "A2p",
            ("multiplicity") := 1
          ),
          rec(
            ("basis") := [ rec( ("1,0,0") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q",
            ("irrep") := "A1pp",
            ("multiplicity") := 1
          ),
          rec(
            ("basis") := [ rec( ("0,1,0") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q",
            ("irrep") := "A2pp",
            ("multiplicity") := 1
          )
        ],
        ("dim") := 3,
        ("harmonic_dim") := 3,
        ("id") := "axial-1",
        ("kind") := "axial",
        ("multiplicities") := rec( ("A1pp") := 1, ("A2p") := 1, ("A2pp") := 1 ),
        ("rank") := 1
      ),
      rec(
        ("blocks") := [
          rec(
            ("basis") := [ rec( ("0,1,1") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q",
            ("irrep") := "A1p",
            ("multiplicity") := 1
          ),
          rec(
            ("basis") := [ rec( ("1,0,1") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q",
            ("irrep") := "A2p",
            ("multiplicity") := 1
          ),
          rec(
            ("basis") := [ rec( ("2,0,0") := 1 ), rec( ("0,2,0") := 1 ), rec( ("0,0,2") := 1 ) ],
            ("dim") := 3,
            ("field") := "Q",
            ("irrep") := "A1pp",
            ("multiplicity") := 3
          ),
          rec(
            ("basis") := [ rec( ("1,1,0") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q",
            ("irrep") := "A2pp",
            ("multiplicity") := 1
          )
        ],
        ("dim") := 6,
        ("harmonic_dim") := 5,
        ("id") := "axial-2",
        ("kind") := "axial",
        ("multiplicities") := rec( ("A1p") := 1, ("A1pp") := 3, ("A2p") := 1, ("A2pp") := 1 ),
        ("rank") := 2
      ),
      rec(
        ("blocks") := [
          rec(
            ("basis") := [ rec( ("1,1,1") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q",
            ("irrep") := "A1p",
            ("multiplicity") := 1
          ),
          rec(
            ("basis") := [ rec( ("2,0,1") := 1 ), rec( ("0,2,1") := 1 ), rec( ("0,0,3") := 1 ) ],
            ("dim") := 3,
            ("field") := "Q",
            ("irrep") := "A2p",
            ("multiplicity") := 3
          ),
          rec(
            ("basis") := [ rec( ("3,0,0") := 1 ), rec( ("1,2,0") := 1 ), rec( ("1,0,2") := 1 ) ],
            ("dim") := 3,
            ("field") := "Q",
            ("irrep") := "A1pp",
            ("multiplicity") := 3
          ),
          rec(
            ("basis") := [ rec( ("2,1,0") := 1 ), rec( ("0,3,0") := 1 ), rec( ("0,1,2") := 1 ) ],
            ("dim") := 3,
            ("field") := "Q",
            ("irrep") := "A2pp",
            ("multiplicity") := 3
          )
        ],
        ("dim") := 10,
        ("harmonic_dim") := 7,
        ("id") := "axial-3",
        ("kind") := "axial",
        ("multiplicities") := rec( ("A1p") := 1, ("A1pp") := 3, ("A2p") := 3, ("A2pp") := 3 ),
        ("rank") := 3
      ),
      rec(
        ("blocks") := [
          rec(
            ("basis") := [
              rec( ("11") := 1 ),
              rec( ("12") := 1 ),
              rec( ("13") := 1 ),
              rec( ("22") := 1 ),
              rec( ("23") := 1 ),
              rec( ("33") := 1 ),
              rec( ("44") := 1 ),
              rec( ("55") := 1 ),
              rec( ("66") := 1 )
            ],
            ("dim") := 9,
            ("field") := "Q",
            ("irrep") := "A1p",
            ("multiplicity") := 9
          ),
          rec(
            ("basis") := [ rec( ("16") := 1 ), rec( ("26") := 1 ), rec( ("36") := 1 ), rec( ("45") := 1 ) ],
            ("dim") := 4,
            ("field") := "Q",
            ("irrep") := "A2p",
            ("multiplicity") := 4
          ),
          rec(
            ("basis") := [ rec( ("14") := 1 ), rec( ("24") := 1 ), rec( ("34") := 1 ), rec( ("56") := 1 ) ],
            ("dim") := 4,
            ("field") := "Q",
            ("irrep") := "A1pp",
            ("multiplicity") := 4
          ),
          rec(
            ("basis") := [ rec( ("15") := 1 ), rec( ("25") := 1 ), rec( ("35") := 1 ), rec( ("46") := 1 ) ],
            ("dim") := 4,
            ("field") := "Q",
            ("irrep") := "A2pp",
            ("multiplicity") := 4
          )
        ],
        ("dim") := 21,
        ("id") := "elastic",
        ("kind") := "polar",
        ("multiplicities") := rec( ("A1p") := 9, ("A1pp") := 4, ("A2p") := 4, ("A2pp") := 4 ),
        ("rank") := 4
      ),
      rec(
        ("blocks") := [
          rec(
            ("basis") := [
              rec( ("11") := 1 ),
              rec( ("12") := 1 ),
              rec( ("13") := 1 ),
              rec( ("26") := 1 ),
              rec( ("35") := 1 )
            ],
            ("dim") := 5,
            ("field") := "Q",
            ("irrep") := "A1p",
            ("multiplicity") := 5
          ),
          rec(
            ("basis") := [
              rec( ("16") := 1 ),
              rec( ("21") := 1 ),
              rec( ("22") := 1 ),
              rec( ("23") := 1 ),
              rec( ("34") := 1 )
            ],
            ("dim") := 5,
            ("field") := "Q",
            ("irrep") := "A2p",
            ("multiplicity") := 5
          ),
          rec(
            ("basis") := [ rec( ("14") := 1 ), rec( ("25") := 1 ), rec( ("36") := 1 ) ],
            ("dim") := 3,
            ("field") := "Q",
            ("irrep") := "A1pp",
            ("multiplicity") := 3
          ),
          rec(
            ("basis") := [
              rec( ("15") := 1 ),
              rec( ("24") := 1 ),
              rec( ("31") := 1 ),
              rec( ("32") := 1 ),
              rec( ("33") := 1 )
            ],
            ("dim") := 5,
            ("field") := "Q",
            ("irrep") := "A2pp",
            ("multiplicity") := 5
          )
        ],
        ("dim") := 18,
        ("id") := "piezoelectric",
        ("kind") := "polar",
        ("multiplicities") := rec( ("A1p") := 5, ("A1pp") := 3, ("A2p") := 5, ("A2pp") := 5 ),
        ("rank") := 3
      ),
      rec(
        ("blocks") := [
          rec(
            ("basis") := [ rec( ("41") := 1 ), rec( ("52") := 1 ), rec( ("63") := 1 ) ],
            ("dim") := 3,
            ("field") := "Q",
            ("irrep") := "A1p",
            ("multiplicity") := 3
          ),
          rec(
            ("basis") := [
              rec( ("13") := 1 ),
              rec( ("23") := 1 ),
              rec( ("33") := 1 ),
              rec( ("42") := 1 ),
              rec( ("51") := 1 )
            ],
            ("dim") := 5,
            ("field") := "Q",
            ("irrep") := "A2p",
            ("multiplicity") := 5
          ),
          rec(
            ("basis") := [
              rec( ("11") := 1 ),
              rec( ("21") := 1 ),
              rec( ("31") := 1 ),
              rec( ("53") := 1 ),
              rec( ("62") := 1 )
            ],
            ("dim") := 5,
            ("field") := "Q",
            ("irrep") := "A1pp",
            ("multiplicity") := 5
          ),
          rec(
            ("basis") := [
              rec( ("12") := 1 ),
              rec( ("22") := 1 ),
              rec( ("32") := 1 ),
              rec( ("43") := 1 ),
              rec( ("61") := 1 )
            ],
            ("dim") := 5,
            ("field") := "Q",
            ("irrep") := "A2pp",
            ("multiplicity") := 5
          )
        ],
        ("dim") := 18,
        ("id") := "electrogyration",
        ("kind") := "axial",
        ("multiplicities") := rec( ("A1p") := 3, ("A1pp") := 5, ("A2p") := 5, ("A2pp") := 5 ),
        ("rank") := 3
      ),
      rec(
        ("blocks") := [
          rec(
            ("basis") := [
              rec( ("11") := 1 ),
              rec( ("12") := 1 ),
              rec( ("13") := 1 ),
              rec( ("21") := 1 ),
              rec( ("22") := 1 ),
              rec( ("23") := 1 ),
              rec( ("31") := 1 ),
              rec( ("32") := 1 ),
              rec( ("33") := 1 ),
              rec( ("44") := 1 ),
              rec( ("55") := 1 ),
              rec( ("66") := 1 )
            ],
            ("dim") := 12,
            ("field") := "Q",
            ("irrep") := "A1p",
            ("multiplicity") := 12
          ),
          rec(
            ("basis") := [
              rec( ("16") := 1 ),
              rec( ("26") := 1 ),
              rec( ("36") := 1 ),
              rec( ("45") := 1 ),
              rec( ("54") := 1 ),
              rec( ("61") := 1 ),
              rec( ("62") := 1 ),
              rec( ("63") := 1 )
            ],
            ("dim") := 8,
            ("field") := "Q",
            ("irrep") := "A2p",
            ("multiplicity") := 8
          ),
          rec(
            ("basis") := [
              rec( ("14") := 1 ),
              rec( ("24") := 1 ),
              rec( ("34") := 1 ),
              rec( ("41") := 1 ),
              rec( ("42") := 1 ),
              rec( ("43") := 1 ),
              rec( ("56") := 1 ),
              rec( ("65") := 1 )
            ],
            ("dim") := 8,
            ("field") := "Q",
            ("irrep") := "A1pp",
            ("multiplicity") := 8
          ),
          rec(
            ("basis") := [
              rec( ("15") := 1 ),
              rec( ("25") := 1 ),
              rec( ("35") := 1 ),
              rec( ("46") := 1 ),
              rec( ("51") := 1 ),
              rec( ("52") := 1 ),
              rec( ("53") := 1 ),
              rec( ("64") := 1 )
            ],
            ("dim") := 8,
            ("field") := "Q",
            ("irrep") := "A2pp",
            ("multiplicity") := 8
          )
        ],
        ("dim") := 36,
        ("id") := "photoelastic",
        ("kind") := "polar",
        ("multiplicities") := rec( ("A1p") := 12, ("A1pp") := 8, ("A2p") := 8, ("A2pp") := 8 ),
        ("rank") := 4
      ),
      rec(
        ("blocks") := [
          rec(
            ("basis") := [
              rec( ("1111") := 1 ),
              rec( ("1122") := 1 ),
              rec( ("1133") := 1 ),
              rec( ("2112") := 1 ),
              rec( ("2222") := 1 ),
              rec( ("2233") := 1 ),
              rec( ("3113") := 1 ),
              rec( ("3223") := 1 ),
              rec( ("3333") := 1 )
            ],
            ("dim") := 9,
            ("field") := "Q",
            ("irrep") := "A1p",
            ("multiplicity") := 9
          ),
          rec(
            ("basis") := [
              rec( ("1112") := 1 ),
              rec( ("1222") := 1 ),
              rec( ("1233") := 1 ),
              rec( ("2111") := 1 ),
              rec( ("2122") := 1 ),
              rec( ("2133") := 1 ),
              rec( ("3123") := 1 )
            ],
            ("dim") := 7,
            ("field") := "Q",
            ("irrep") := "A2p",
            ("multiplicity") := 7
          ),
          rec(
            ("basis") := [
              rec( ("1123") := 1 ),
              rec( ("2113") := 1 ),
              rec( ("2223") := 1 ),
              rec( ("2333") := 1 ),
              rec( ("3112") := 1 ),
              rec( ("3222") := 1 ),
              rec( ("3233") := 1 )
            ],
            ("dim") := 7,
            ("field") := "Q",
            ("irrep") := "A1pp",
            ("multiplicity") := 7
          ),
          rec(
            ("basis") := [
              rec( ("1113") := 1 ),
              rec( ("1223") := 1 ),
              rec( ("1333") := 1 ),
              rec( ("2123") := 1 ),
              rec( ("3111") := 1 ),
              rec( ("3122") := 1 ),
              rec( ("3133") := 1 )
            ],
            ("dim") := 7,
            ("field") := "Q",
            ("irrep") := "A2pp",
            ("multiplicity") := 7
          )
        ],
        ("dim") := 30,
        ("id") := "third-harmonic",
        ("kind") := "polar",
        ("multiplicities") := rec( ("A1p") := 9, ("A1pp") := 7, ("A2p") := 7, ("A2pp") := 7 ),
        ("rank") := 4
      ),
      rec(
        ("dim") := 81,
        ("id") := "general-4",
        ("kind") := "polar",
        ("multiplicities") := rec( ("A1p") := 21, ("A1pp") := 20, ("A2p") := 20, ("A2pp") := 20 ),
        ("rank") := 4
      )
    ]
  ),
  ("character_table") := rec(
    ("class_count") := 4,
    ("classes") := [
      rec(
        ("ambivalent") := true,
        ("angle") := [ 0, 1 ],
        ("axis_order_n") := 1,
        ("axis_type") := "identity",
        ("centralizer_order") := 4,
        ("det") := 1,
        ("display") := "E",
        ("element_order") := 1,
        ("id") := "E",
        ("inverse_class") := "E",
        ("label") := "E",
        ("pole") := rec( ("kind") := "none" ),
        ("power_map") := "E",
        ("power_maps") := rec( ("2") := "E" ),
        ("size") := 1
      ),
      rec(
        ("ambivalent") := true,
        ("angle") := [ 1, 2 ],
        ("axis_order_n") := 2,
        ("axis_type") := "perpendicular",
        ("centralizer_order") := 4,
        ("det") := 1,
        ("display") := "C_{2}",
        ("element_order") := 2,
        ("id") := "C2",
        ("inverse_class") := "C2",
        ("label") := "C_2",
        ("pole") := rec( ("azimuth_turn") := [ 0, 1 ], ("kind") := "axis" ),
        ("power_map") := "E",
        ("power_maps") := rec( ("2") := "E" ),
        ("size") := 1
      ),
      rec(
        ("ambivalent") := true,
        ("angle") := [ 0, 1 ],
        ("axis_order_n") := 2,
        ("axis_type") := "horizontal-mirror",
        ("centralizer_order") := 4,
        ("det") := -1,
        ("display") := "\\sigma_{h}",
        ("element_order") := 2,
        ("id") := "sh",
        ("inverse_class") := "sh",
        ("label") := "sigma_h",
        ("pole") := rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "plane_normal" ),
        ("power_map") := "E",
        ("power_maps") := rec( ("2") := "E" ),
        ("size") := 1
      ),
      rec(
        ("ambivalent") := true,
        ("angle") := [ 0, 1 ],
        ("axis_order_n") := 2,
        ("axis_type") := "vertical-mirror",
        ("centralizer_order") := 4,
        ("det") := -1,
        ("display") := "\\sigma_{v}",
        ("element_order") := 2,
        ("id") := "sv",
        ("inverse_class") := "sv",
        ("label") := "sigma_v",
        ("pole") := rec( ("azimuth_turn") := [ 0, 1 ], ("kind") := "plane_normal_in_xy" ),
        ("power_map") := "E",
        ("power_maps") := rec( ("2") := "E" ),
        ("size") := 1
      )
    ],
    ("irreps") := [
      rec(
        ("bethe") := "Gamma_1",
        ("bilbao") := "Gamma_1",
        ("chi") := [ 1, 1, 1, 1 ],
        ("conjugate_of") := fail,
        ("dim") := 1,
        ("display") := "A_{1}'",
        ("frobenius_schur") := 1,
        ("id") := "A1p",
        ("image") := "C_1",
        ("kernel") := "n04",
        ("label") := "A_1'",
        ("matrices") := rec(
          ("by_element") := [ [ [ 1 ] ], [ [ 1 ] ], [ [ 1 ] ], [ [ 1 ] ] ],
          ("construction") := rec( ("method") := "linear", ("note") := "D(g) = [chi(g)]" ),
          ("dim") := 1,
          ("unitary") := true
        ),
        ("mulliken") := "A_1'",
        ("pair_label") := fail
      ),
      rec(
        ("bethe") := "Gamma_2",
        ("bilbao") := "Gamma_4",
        ("chi") := [ 1, -1, 1, -1 ],
        ("conjugate_of") := fail,
        ("dim") := 1,
        ("display") := "A_{2}'",
        ("frobenius_schur") := 1,
        ("id") := "A2p",
        ("image") := "C_2",
        ("kernel") := "n02",
        ("label") := "A_2'",
        ("matrices") := rec(
          ("by_element") := [ [ [ 1 ] ], [ [ -1 ] ], [ [ 1 ] ], [ [ -1 ] ] ],
          ("construction") := rec( ("method") := "linear", ("note") := "D(g) = [chi(g)]" ),
          ("dim") := 1,
          ("unitary") := true
        ),
        ("mulliken") := "A_2'",
        ("pair_label") := fail
      ),
      rec(
        ("bethe") := "Gamma_3",
        ("bilbao") := "Gamma_2",
        ("chi") := [ 1, 1, -1, -1 ],
        ("conjugate_of") := fail,
        ("dim") := 1,
        ("display") := "A_{1}''",
        ("frobenius_schur") := 1,
        ("id") := "A1pp",
        ("image") := "C_2",
        ("kernel") := "n01",
        ("label") := "A_1''",
        ("matrices") := rec(
          ("by_element") := [ [ [ 1 ] ], [ [ 1 ] ], [ [ -1 ] ], [ [ -1 ] ] ],
          ("construction") := rec( ("method") := "linear", ("note") := "D(g) = [chi(g)]" ),
          ("dim") := 1,
          ("unitary") := true
        ),
        ("mulliken") := "A_1''",
        ("pair_label") := fail
      ),
      rec(
        ("bethe") := "Gamma_4",
        ("bilbao") := "Gamma_3",
        ("chi") := [ 1, -1, -1, 1 ],
        ("conjugate_of") := fail,
        ("dim") := 1,
        ("display") := "A_{2}''",
        ("frobenius_schur") := 1,
        ("id") := "A2pp",
        ("image") := "C_2",
        ("kernel") := "n03",
        ("label") := "A_2''",
        ("matrices") := rec(
          ("by_element") := [ [ [ 1 ] ], [ [ -1 ] ], [ [ -1 ] ], [ [ 1 ] ] ],
          ("construction") := rec( ("method") := "linear", ("note") := "D(g) = [chi(g)]" ),
          ("dim") := 1,
          ("unitary") := true
        ),
        ("mulliken") := "A_2''",
        ("pair_label") := fail
      )
    ]
  ),
  ("clebsch_gordan") := rec(
    ("irreps") := [ "A1p", "A2p", "A1pp", "A2pp" ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "A1p",
        ("b") := "A1p",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "A1p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1p",
        ("b") := "A2p",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "A2p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1p",
        ("b") := "A1pp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "A1pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1p",
        ("b") := "A2pp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "A2pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2p",
        ("b") := "A2p",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "A1p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2p",
        ("b") := "A1pp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "A2pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2p",
        ("b") := "A2pp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "A1pp",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1pp",
        ("b") := "A1pp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "A1p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A1pp",
        ("b") := "A2pp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "A2p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A2pp",
        ("b") := "A2pp",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "A1p",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      )
    ]
  ),
  ("elements") := rec(
    ("count") := 4,
    ("identity_index") := 0,
    ("items") := [
      rec(
        ("angle") := [ 0, 1 ],
        ("class_id") := "E",
        ("class_label") := "E",
        ("det") := 1,
        ("euler") := rec(
          ("alpha") := rec( ("turn") := [ 0, 1 ] ),
          ("beta") := rec( ("turn") := [ 0, 1 ] ),
          ("gamma") := rec( ("turn") := [ 0, 1 ] )
        ),
        ("index") := 0,
        ("inverse") := 0,
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, 1 ] ],
        ("operation") := rec(
          ("axis_count") := 0,
          ("axis_index") := fail,
          ("name") := "E",
          ("root") := "E",
          ("sense") := fail
        ),
        ("order") := 1,
        ("pole") := rec( ("kind") := "none" ),
        ("symbol") := "E"
      ),
      rec(
        ("angle") := [ 1, 2 ],
        ("class_id") := "C2",
        ("class_label") := "C_2",
        ("det") := 1,
        ("euler") := rec(
          ("alpha") := rec( ("turn") := [ 0, 1 ] ),
          ("beta") := rec( ("turn") := [ 1, 2 ] ),
          ("gamma") := rec( ("turn") := [ 1, 2 ] )
        ),
        ("index") := 1,
        ("inverse") := 1,
        ("matrix") := [ [ 1, 0, 0 ], [ 0, -1, 0 ], [ 0, 0, -1 ] ],
        ("operation") := rec(
          ("axis_count") := 1,
          ("axis_index") := 1,
          ("name") := "C_2",
          ("root") := "C_2",
          ("sense") := fail
        ),
        ("order") := 2,
        ("pole") := rec( ("cartesian") := [ 1, 0, 0 ], ("kind") := "axis" ),
        ("symbol") := "C_2"
      ),
      rec(
        ("angle") := [ 0, 1 ],
        ("class_id") := "sh",
        ("class_label") := "sigma_h",
        ("det") := -1,
        ("euler") := rec(
          ("alpha") := rec( ("turn") := [ 0, 1 ] ),
          ("beta") := rec( ("turn") := [ 0, 1 ] ),
          ("gamma") := rec( ("turn") := [ 1, 2 ] )
        ),
        ("index") := 2,
        ("inverse") := 2,
        ("matrix") := [ [ 1, 0, 0 ], [ 0, 1, 0 ], [ 0, 0, -1 ] ],
        ("operation") := rec(
          ("axis_count") := 1,
          ("axis_index") := 1,
          ("name") := "sigma_h",
          ("root") := "sigma_h",
          ("sense") := fail
        ),
        ("order") := 2,
        ("pole") := rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "plane_normal" ),
        ("symbol") := "sigma_h"
      ),
      rec(
        ("angle") := [ 0, 1 ],
        ("class_id") := "sv",
        ("class_label") := "sigma_v",
        ("det") := -1,
        ("euler") := rec(
          ("alpha") := rec( ("turn") := [ 0, 1 ] ),
          ("beta") := rec( ("turn") := [ 1, 2 ] ),
          ("gamma") := rec( ("turn") := [ 0, 1 ] )
        ),
        ("index") := 3,
        ("inverse") := 3,
        ("matrix") := [ [ 1, 0, 0 ], [ 0, -1, 0 ], [ 0, 0, 1 ] ],
        ("operation") := rec(
          ("axis_count") := 1,
          ("axis_index") := 1,
          ("name") := "sigma_v",
          ("root") := "sigma_v",
          ("sense") := fail
        ),
        ("order") := 2,
        ("pole") := rec( ("cartesian") := [ 0, 1, 0 ], ("kind") := "plane_normal" ),
        ("symbol") := "sigma_v"
      )
    ],
    ("multiplication_table") := [ [ 0, 1, 2, 3 ], [ 1, 0, 3, 2 ], [ 2, 3, 0, 1 ], [ 3, 2, 1, 0 ] ]
  ),
  ("fundamental_domain") := rec(
    ("cell") := rec(
      ("facets") := [
        rec(
          ("angle") := [ 1, 2 ],
          ("distance") := 1,
          ("element") := 1,
          ("inverse") := 1,
          ("unit_axis") := [ 1, 0, 0 ]
        )
      ],
      ("shape") := "slab",
      ("vertices") := []
    ),
    ("components") := [ "proper" ],
    ("harmonics") := rec(
      ("blocks") := "rotation/D1h#/subduction_basis",
      ("count") := [
        rec( ("J") := 0, ("harmonics") := 1, ("invariants") := 1, ("p") := 1 ),
        rec( ("J") := 0, ("harmonics") := 0, ("invariants") := 0, ("p") := -1 ),
        rec( ("J") := 1, ("harmonics") := 0, ("invariants") := 0, ("p") := 1 ),
        rec( ("J") := 1, ("harmonics") := 3, ("invariants") := 1, ("p") := -1 ),
        rec( ("J") := 2, ("harmonics") := 10, ("invariants") := 2, ("p") := 1 ),
        rec( ("J") := 2, ("harmonics") := 5, ("invariants") := 1, ("p") := -1 ),
        rec( ("J") := 3, ("harmonics") := 7, ("invariants") := 1, ("p") := 1 ),
        rec( ("J") := 3, ("harmonics") := 14, ("invariants") := 2, ("p") := -1 ),
        rec( ("J") := 4, ("harmonics") := 27, ("invariants") := 3, ("p") := 1 ),
        rec( ("J") := 4, ("harmonics") := 18, ("invariants") := 2, ("p") := -1 ),
        rec( ("J") := 5, ("harmonics") := 22, ("invariants") := 2, ("p") := 1 ),
        rec( ("J") := 5, ("harmonics") := 33, ("invariants") := 3, ("p") := -1 ),
        rec( ("J") := 6, ("harmonics") := 52, ("invariants") := 4, ("p") := 1 ),
        rec( ("J") := 6, ("harmonics") := 39, ("invariants") := 3, ("p") := -1 ),
        rec( ("J") := 7, ("harmonics") := 45, ("invariants") := 3, ("p") := 1 ),
        rec( ("J") := 7, ("harmonics") := 60, ("invariants") := 4, ("p") := -1 ),
        rec( ("J") := 8, ("harmonics") := 85, ("invariants") := 5, ("p") := 1 ),
        rec( ("J") := 8, ("harmonics") := 68, ("invariants") := 4, ("p") := -1 ),
        rec( ("J") := 9, ("harmonics") := 76, ("invariants") := 4, ("p") := 1 ),
        rec( ("J") := 9, ("harmonics") := 95, ("invariants") := 5, ("p") := -1 ),
        rec( ("J") := 10, ("harmonics") := 126, ("invariants") := 6, ("p") := 1 ),
        rec( ("J") := 10, ("harmonics") := 105, ("invariants") := 5, ("p") := -1 )
      ],
      ("determinant") := "A1pp",
      ("euler") := "rotation/SO3#/character_functions/irrep_families/0/matrices/general_element/euler",
      ("generating_function") := rec(
        ("denominator") := [ 1, 1, 2, 2 ],
        ("numerators") := [
          rec(
            ("coefficients") := [ 1, 1, 3, -5 ],
            ("irrep_id") := "A1p",
            ("parity") := "(-1)^J"
          ),
          rec(
            ("coefficients") := [ 0, 0, 5, -3, -1, -1 ],
            ("irrep_id") := "A1pp",
            ("parity") := "-(-1)^J"
          )
        ]
      ),
      ("norm") := rec(
        ("divisor") := rec( ("coefficient") := 2, ("constant") := 1, ("index_symbol") := "J" ),
        ("rule") := "the integral of |f_(kappa,m)|^2 over the domain is vol(domain)/(2J+1)",
        ("volume") := "rotation/D1h#/fundamental_domain/volumes/domain"
      ),
      ("rule") := "f_(kappa,m)(Q) = sum_(m') conj(c_(m')) D^(J,p)(Q)_(m'm), m = J, ..., -J, for the vector c = (c_J, ..., c_-J) of the copy kappa at J of the trivial irrep (p = (-1)^J) or of the determinant character (p = -(-1)^J), the amplitudes of its kets, and D^(J,p) the matrices of O(3) of the relation `euler`; then f_(kappa,m)(g Q) = f_(kappa,m)(Q) for every g of G: a function on the cosets G Q",
      ("trivial") := "A1p"
    ),
    ("space") := rec( ("lens") := [ 4, 1 ], ("name") := "lens space" ),
    ("volumes") := rec(
      ("cell") := rec( ("coefficient") := [ 4, 1 ], ("dimension") := 3, ("pi_power") := 2 ),
      ("domain") := rec( ("coefficient") := [ 4, 1 ], ("dimension") := 3, ("pi_power") := 2 ),
      ("group") := rec( ("coefficient") := [ 4, 1 ], ("dimension") := 0, ("pi_power") := 0 ),
      ("o3") := rec( ("coefficient") := [ 16, 1 ], ("dimension") := 3, ("pi_power") := 2 )
    )
  ),
  ("fusion") := rec(
    ("identity") := "A1p",
    ("irreps") := [ "A1p", "A2p", "A1pp", "A2pp" ],
    ("kind") := "table",
    ("n_irreps") := 4,
    ("products") := [
      rec(
        ("a") := "A1p",
        ("antisymmetric") := [],
        ("b") := "A1p",
        ("diagonal") := true,
        ("display") := "A_1'",
        ("symmetric") := [ rec( ("irrep") := "A1p", ("mult") := 1 ) ],
        ("terms") := [ rec( ("irrep") := "A1p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "A1p",
        ("b") := "A2p",
        ("diagonal") := false,
        ("display") := "A_2'",
        ("terms") := [ rec( ("irrep") := "A2p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "A1p",
        ("b") := "A1pp",
        ("diagonal") := false,
        ("display") := "A_1''",
        ("terms") := [ rec( ("irrep") := "A1pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "A1p",
        ("b") := "A2pp",
        ("diagonal") := false,
        ("display") := "A_2''",
        ("terms") := [ rec( ("irrep") := "A2pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "A2p",
        ("antisymmetric") := [],
        ("b") := "A2p",
        ("diagonal") := true,
        ("display") := "A_1'",
        ("symmetric") := [ rec( ("irrep") := "A1p", ("mult") := 1 ) ],
        ("terms") := [ rec( ("irrep") := "A1p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "A2p",
        ("b") := "A1pp",
        ("diagonal") := false,
        ("display") := "A_2''",
        ("terms") := [ rec( ("irrep") := "A2pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "A2p",
        ("b") := "A2pp",
        ("diagonal") := false,
        ("display") := "A_1''",
        ("terms") := [ rec( ("irrep") := "A1pp", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "A1pp",
        ("antisymmetric") := [],
        ("b") := "A1pp",
        ("diagonal") := true,
        ("display") := "A_1'",
        ("symmetric") := [ rec( ("irrep") := "A1p", ("mult") := 1 ) ],
        ("terms") := [ rec( ("irrep") := "A1p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "A1pp",
        ("b") := "A2pp",
        ("diagonal") := false,
        ("display") := "A_2'",
        ("terms") := [ rec( ("irrep") := "A2p", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "A2pp",
        ("antisymmetric") := [],
        ("b") := "A2pp",
        ("diagonal") := true,
        ("display") := "A_1'",
        ("symmetric") := [ rec( ("irrep") := "A1p", ("mult") := 1 ) ],
        ("terms") := [ rec( ("irrep") := "A1p", ("mult") := 1 ) ]
      )
    ]
  ),
  ("group") := rec(
    ("abstract_type") := "Z_2 x Z_2",
    ("allowed_properties") := [
      rec(
        ("jahn") := "V",
        ("properties") := [ "pyroelectricity", "the electrocaloric effect" ],
        ("spaces") := [ "polar-1" ]
      ),
      rec(
        ("jahn") := "e[V2]",
        ("properties") := [ "optical activity" ],
        ("spaces") := [ "axial-2" ]
      ),
      rec(
        ("jahn") := "{V2}V",
        ("properties") := [ "the dielectric tensor to first order in the wave vector" ],
        ("spaces") := [ "polar-1", "axial-2" ]
      ),
      rec(
        ("jahn") := "V[V2]",
        ("properties") := [
          "piezoelectricity",
          "the Pockels effect",
          "the real part of second-harmonic generation",
          "the real part of optical rectification",
          "the magnetoelectric effect quadratic in the magnetic field"
        ],
        ("spaces") := [ "piezoelectric" ]
      ),
      rec(
        ("jahn") := "[V3]",
        ("properties") := [ "the real part of the second-order susceptibility without dispersion" ],
        ("spaces") := [ "polar-3" ]
      ),
      rec(
        ("jahn") := "V3",
        ("properties") := [ "the real part of the second-order susceptibility" ],
        ("spaces") := [ "polar-1", "axial-2", "piezoelectric" ]
      ),
      rec(
        ("jahn") := "e[V2]V",
        ("properties") := [ "electrogyration" ],
        ("spaces") := [ "electrogyration" ]
      ),
      rec(
        ("jahn") := "eV[V2]",
        ("properties") := [ "the imaginary part of second-harmonic generation by a magnetic dipole" ],
        ("spaces") := [ "piezoelectric" ]
      ),
      rec(
        ("jahn") := "e[V3]",
        ("properties") := [
          "the imaginary part of the second-order susceptibility of a magnetic dipole without dispersion"
        ],
        ("spaces") := [ "axial-3" ]
      )
    ],
    ("alternative_names") := [ rec( ("schoenflies") := "C_2v", ("source") := fail ) ],
    ("altmann_T") := 50,
    ("automorphisms") := rec(
      ("class_orbits") := [ [ "E" ], [ "C2", "sh", "sv" ] ],
      ("induced_class_orbits") := [ [ "E" ], [ "C2" ], [ "sh", "sv" ] ],
      ("induced_irrep_orbits") := [ [ "A1p" ], [ "A2p", "A2pp" ], [ "A1pp" ] ],
      ("induced_order") := 2,
      ("inner_order") := 1,
      ("irrep_orbits") := [ [ "A1p" ], [ "A2p", "A1pp", "A2pp" ] ],
      ("order") := 6,
      ("outer_order") := 6
    ),
    ("center") := rec(
      ("index") := 1,
      ("node") := "n04",
      ("o3_class") := "C2v",
      ("order") := 4,
      ("schoenflies") := "C_2v"
    ),
    ("centralizer") := rec( ("normalizer_index") := 2, ("schoenflies") := "D_2h" ),
    ("commutator_subgroup") := rec(
      ("index") := 4,
      ("node") := "n00",
      ("o3_class") := "C1",
      ("order") := 1,
      ("schoenflies") := "C_1"
    ),
    ("contains_inversion") := false,
    ("contains_sigma_h") := true,
    ("conway_smith") := "CD(2)",
    ("crystal_family") := "orthorhombic",
    ("crystal_system") := "orthorhombic",
    ("crystallographic") := true,
    ("determinant_character") := "A1pp",
    ("family") := rec( ("N") := 1, ("name") := "Dnh" ),
    ("gap_smallgroup_id") := [ 4, 2 ],
    ("hermann_mauguin") := "mm2",
    ("hk") := rec( ("H") := "D_2", ("K") := "D_1" ),
    ("ihrig_golubitsky") := "D_2^z",
    ("lattices") := [
      rec( ("bravais") := "oP", ("holohedry") := "D_2h" ),
      rec( ("bravais") := "oS", ("holohedry") := "D_2h" ),
      rec( ("bravais") := "oI", ("holohedry") := "D_2h" ),
      rec( ("bravais") := "oF", ("holohedry") := "D_2h" )
    ],
    ("laue_class") := rec( ("index") := 2, ("schoenflies") := "D_2h" ),
    ("normalizer") := rec( ("index") := 4, ("schoenflies") := "D_4h" ),
    ("o3_conjugates") := [ "C2v" ],
    ("olive") := "D_2^v",
    ("orbifold") := "*22",
    ("order") := 4,
    ("polar") := true,
    ("principal_axis") := [ 0, 0, 1 ],
    ("product_form") := rec(
      ("count") := rec( ("direct") := 3, ("semidirect") := 0 ),
      ("decomposable") := true,
      ("direct") := [
        rec(
          ("H") := rec(
            ("class_ids") := [ "C2", "E" ],
            ("class_size") := 1,
            ("node") := "n01",
            ("o3_class") := "C2",
            ("order") := 2,
            ("schoenflies") := "C_2"
          ),
          ("K") := rec(
            ("class_ids") := [ "E", "sh" ],
            ("class_size") := 1,
            ("node") := "n02",
            ("o3_class") := "C1v",
            ("order") := 2,
            ("schoenflies") := "C_s"
          ),
          ("symbol") := "C_2 x C_s"
        ),
        rec(
          ("H") := rec(
            ("class_ids") := [ "C2", "E" ],
            ("class_size") := 1,
            ("node") := "n01",
            ("o3_class") := "C2",
            ("order") := 2,
            ("schoenflies") := "C_2"
          ),
          ("K") := rec(
            ("class_ids") := [ "E", "sv" ],
            ("class_size") := 1,
            ("node") := "n03",
            ("o3_class") := "C1v",
            ("order") := 2,
            ("schoenflies") := "C_s"
          ),
          ("symbol") := "C_2 x C_s"
        ),
        rec(
          ("H") := rec(
            ("class_ids") := [ "E", "sh" ],
            ("class_size") := 1,
            ("node") := "n02",
            ("o3_class") := "C1v",
            ("order") := 2,
            ("schoenflies") := "C_s"
          ),
          ("K") := rec(
            ("class_ids") := [ "E", "sv" ],
            ("class_size") := 1,
            ("node") := "n03",
            ("o3_class") := "C1v",
            ("order") := 2,
            ("schoenflies") := "C_s"
          ),
          ("symbol") := "C_s x C_s"
        )
      ],
      ("rotation_subgroup") := rec(
        ("improper_complements") := [
          rec(
            ("kind") := "direct",
            ("node") := "n02",
            ("o3_class") := "C1v",
            ("schoenflies") := "C_s"
          ),
          rec(
            ("kind") := "direct",
            ("node") := "n03",
            ("o3_class") := "C1v",
            ("schoenflies") := "C_s"
          )
        ],
        ("index") := 2,
        ("node") := "n01",
        ("o3_class") := "C2",
        ("schoenflies") := "C_2"
      ),
      ("semidirect") := []
    ),
    ("rotation_subgroup") := "C_2",
    ("schoenflies") := "D_1h",
    ("schur_multiplier") := rec(
      ("invariants") := [ 2 ],
      ("order") := 2,
      ("other_classes") := 0,
      ("spinor_class") := "nontrivial"
    ),
    ("symmetry_number") := 2,
    ("type") := "III"
  ),
  ("invariants") := rec(
    ("hilbert_series") := rec( ("denominator") := [ 2, 1, 2 ], ("numerator") := [ 1 ] ),
    ("polynomial_ring") := true,
    ("polynomials") := [
      rec(
        ("degree") := 1,
        ("generator") := true,
        ("poly") := rec( ("1,0,0") := 1 ),
        ("primary") := true
      ),
      rec(
        ("degree") := 2,
        ("generator") := true,
        ("poly") := rec( ("0,0,2") := 1, ("0,2,0") := 1, ("2,0,0") := 1 ),
        ("primary") := true
      ),
      rec(
        ("degree") := 2,
        ("generator") := true,
        ("poly") := rec( ("0,0,2") := -1, ("0,2,0") := 1 ),
        ("primary") := true
      )
    ],
    ("vector_pairs") := [
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 3 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 5 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 9 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 12 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 18 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 5 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 12 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 16 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 27 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 9 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 16 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 28 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 12 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 27 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 18 )
        ],
        ("kinds") := [ "polar", "polar" ],
        ("polynomials") := [
          rec(
            ("a") := 1,
            ("b") := 1,
            ("basis") := [
              rec( ("1,0,0;1,0,0") := 1 ),
              rec( ("0,1,0;0,1,0") := 1 ),
              rec( ("0,0,1;0,0,1") := 1 )
            ]
          ),
          rec(
            ("a") := 1,
            ("b") := 2,
            ("basis") := [
              rec( ("1,0,0;2,0,0") := 1 ),
              rec( ("1,0,0;0,2,0") := 1 ),
              rec( ("1,0,0;0,0,2") := 1 ),
              rec( ("0,1,0;1,1,0") := 1 ),
              rec( ("0,0,1;1,0,1") := 1 )
            ]
          ),
          rec(
            ("a") := 1,
            ("b") := 3,
            ("basis") := [
              rec( ("1,0,0;3,0,0") := 1 ),
              rec( ("1,0,0;1,2,0") := 1 ),
              rec( ("1,0,0;1,0,2") := 1 ),
              rec( ("0,1,0;2,1,0") := 1 ),
              rec( ("0,1,0;0,3,0") := 1 ),
              rec( ("0,1,0;0,1,2") := 1 ),
              rec( ("0,0,1;2,0,1") := 1 ),
              rec( ("0,0,1;0,2,1") := 1 ),
              rec( ("0,0,1;0,0,3") := 1 )
            ]
          ),
          rec(
            ("a") := 2,
            ("b") := 1,
            ("basis") := [
              rec( ("2,0,0;1,0,0") := 1 ),
              rec( ("1,1,0;0,1,0") := 1 ),
              rec( ("1,0,1;0,0,1") := 1 ),
              rec( ("0,2,0;1,0,0") := 1 ),
              rec( ("0,0,2;1,0,0") := 1 )
            ]
          ),
          rec(
            ("a") := 2,
            ("b") := 2,
            ("basis") := [
              rec( ("2,0,0;2,0,0") := 1 ),
              rec( ("2,0,0;0,2,0") := 1 ),
              rec( ("2,0,0;0,0,2") := 1 ),
              rec( ("1,1,0;1,1,0") := 1 ),
              rec( ("1,0,1;1,0,1") := 1 ),
              rec( ("0,2,0;2,0,0") := 1 ),
              rec( ("0,2,0;0,2,0") := 1 ),
              rec( ("0,2,0;0,0,2") := 1 ),
              rec( ("0,1,1;0,1,1") := 1 ),
              rec( ("0,0,2;2,0,0") := 1 ),
              rec( ("0,0,2;0,2,0") := 1 ),
              rec( ("0,0,2;0,0,2") := 1 )
            ]
          ),
          rec(
            ("a") := 3,
            ("b") := 1,
            ("basis") := [
              rec( ("3,0,0;1,0,0") := 1 ),
              rec( ("2,1,0;0,1,0") := 1 ),
              rec( ("2,0,1;0,0,1") := 1 ),
              rec( ("1,2,0;1,0,0") := 1 ),
              rec( ("1,0,2;1,0,0") := 1 ),
              rec( ("0,3,0;0,1,0") := 1 ),
              rec( ("0,2,1;0,0,1") := 1 ),
              rec( ("0,1,2;0,1,0") := 1 ),
              rec( ("0,0,3;0,0,1") := 1 )
            ]
          )
        ]
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 2 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 5 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 7 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 12 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 15 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 3 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 12 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 12 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 27 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 7 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 16 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 24 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 9 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 27 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 15 )
        ],
        ("kinds") := [ "polar", "axial" ],
        ("polynomials") := [
          rec(
            ("a") := 1,
            ("b") := 1,
            ("basis") := [ rec( ("0,1,0;0,0,1") := 1 ), rec( ("0,0,1;0,1,0") := 1 ) ]
          ),
          rec(
            ("a") := 1,
            ("b") := 2,
            ("basis") := [
              rec( ("1,0,0;2,0,0") := 1 ),
              rec( ("1,0,0;0,2,0") := 1 ),
              rec( ("1,0,0;0,0,2") := 1 ),
              rec( ("0,1,0;1,1,0") := 1 ),
              rec( ("0,0,1;1,0,1") := 1 )
            ]
          ),
          rec(
            ("a") := 1,
            ("b") := 3,
            ("basis") := [
              rec( ("1,0,0;1,1,1") := 1 ),
              rec( ("0,1,0;2,0,1") := 1 ),
              rec( ("0,1,0;0,2,1") := 1 ),
              rec( ("0,1,0;0,0,3") := 1 ),
              rec( ("0,0,1;2,1,0") := 1 ),
              rec( ("0,0,1;0,3,0") := 1 ),
              rec( ("0,0,1;0,1,2") := 1 )
            ]
          ),
          rec(
            ("a") := 2,
            ("b") := 1,
            ("basis") := [
              rec( ("1,1,0;0,0,1") := 1 ),
              rec( ("1,0,1;0,1,0") := 1 ),
              rec( ("0,1,1;1,0,0") := 1 )
            ]
          ),
          rec(
            ("a") := 2,
            ("b") := 2,
            ("basis") := [
              rec( ("2,0,0;2,0,0") := 1 ),
              rec( ("2,0,0;0,2,0") := 1 ),
              rec( ("2,0,0;0,0,2") := 1 ),
              rec( ("1,1,0;1,1,0") := 1 ),
              rec( ("1,0,1;1,0,1") := 1 ),
              rec( ("0,2,0;2,0,0") := 1 ),
              rec( ("0,2,0;0,2,0") := 1 ),
              rec( ("0,2,0;0,0,2") := 1 ),
              rec( ("0,1,1;0,1,1") := 1 ),
              rec( ("0,0,2;2,0,0") := 1 ),
              rec( ("0,0,2;0,2,0") := 1 ),
              rec( ("0,0,2;0,0,2") := 1 )
            ]
          ),
          rec(
            ("a") := 3,
            ("b") := 1,
            ("basis") := [
              rec( ("2,1,0;0,0,1") := 1 ),
              rec( ("2,0,1;0,1,0") := 1 ),
              rec( ("1,1,1;1,0,0") := 1 ),
              rec( ("0,3,0;0,0,1") := 1 ),
              rec( ("0,2,1;0,1,0") := 1 ),
              rec( ("0,1,2;0,0,1") := 1 ),
              rec( ("0,0,3;0,1,0") := 1 )
            ]
          )
        ]
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 3 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 3 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 9 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 9 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 18 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 3 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 12 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 12 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 27 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 9 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 12 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 28 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 9 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 27 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 18 )
        ],
        ("kinds") := [ "axial", "axial" ],
        ("polynomials") := [
          rec(
            ("a") := 1,
            ("b") := 1,
            ("basis") := [
              rec( ("1,0,0;1,0,0") := 1 ),
              rec( ("0,1,0;0,1,0") := 1 ),
              rec( ("0,0,1;0,0,1") := 1 )
            ]
          ),
          rec(
            ("a") := 1,
            ("b") := 2,
            ("basis") := [
              rec( ("1,0,0;0,1,1") := 1 ),
              rec( ("0,1,0;1,0,1") := 1 ),
              rec( ("0,0,1;1,1,0") := 1 )
            ]
          ),
          rec(
            ("a") := 1,
            ("b") := 3,
            ("basis") := [
              rec( ("1,0,0;3,0,0") := 1 ),
              rec( ("1,0,0;1,2,0") := 1 ),
              rec( ("1,0,0;1,0,2") := 1 ),
              rec( ("0,1,0;2,1,0") := 1 ),
              rec( ("0,1,0;0,3,0") := 1 ),
              rec( ("0,1,0;0,1,2") := 1 ),
              rec( ("0,0,1;2,0,1") := 1 ),
              rec( ("0,0,1;0,2,1") := 1 ),
              rec( ("0,0,1;0,0,3") := 1 )
            ]
          ),
          rec(
            ("a") := 2,
            ("b") := 1,
            ("basis") := [
              rec( ("1,1,0;0,0,1") := 1 ),
              rec( ("1,0,1;0,1,0") := 1 ),
              rec( ("0,1,1;1,0,0") := 1 )
            ]
          ),
          rec(
            ("a") := 2,
            ("b") := 2,
            ("basis") := [
              rec( ("2,0,0;2,0,0") := 1 ),
              rec( ("2,0,0;0,2,0") := 1 ),
              rec( ("2,0,0;0,0,2") := 1 ),
              rec( ("1,1,0;1,1,0") := 1 ),
              rec( ("1,0,1;1,0,1") := 1 ),
              rec( ("0,2,0;2,0,0") := 1 ),
              rec( ("0,2,0;0,2,0") := 1 ),
              rec( ("0,2,0;0,0,2") := 1 ),
              rec( ("0,1,1;0,1,1") := 1 ),
              rec( ("0,0,2;2,0,0") := 1 ),
              rec( ("0,0,2;0,2,0") := 1 ),
              rec( ("0,0,2;0,0,2") := 1 )
            ]
          ),
          rec(
            ("a") := 3,
            ("b") := 1,
            ("basis") := [
              rec( ("3,0,0;1,0,0") := 1 ),
              rec( ("2,1,0;0,1,0") := 1 ),
              rec( ("2,0,1;0,0,1") := 1 ),
              rec( ("1,2,0;1,0,0") := 1 ),
              rec( ("1,0,2;1,0,0") := 1 ),
              rec( ("0,3,0;0,1,0") := 1 ),
              rec( ("0,2,1;0,0,1") := 1 ),
              rec( ("0,1,2;0,1,0") := 1 ),
              rec( ("0,0,3;0,0,1") := 1 )
            ]
          )
        ]
      )
    ]
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/D1h.json.gz",
    ("levels") := [
      rec(
        ("dimension") := 1,
        ("level") := "A1p",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1p", ("multiplicity") := 1 ) ] ),
        ("properties") := rec( ("g_matrix_rank") := 0, ("operator_span") := 0, ("splits_first_order") := rec( ) ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 0, 0, 1, 1, 2 ] ),
          ("polar") := rec( ("count") := [ 1, 1, 2, 2, 3 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 0, 0, 1 ] ),
          ("polar") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] )
        )
      ),
      rec(
        ("dimension") := 1,
        ("level") := "A2p",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1p", ("multiplicity") := 1 ) ] ),
        ("properties") := rec( ("g_matrix_rank") := 0, ("operator_span") := 0, ("splits_first_order") := rec( ) ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 0, 0, 1, 1, 2 ] ),
          ("polar") := rec( ("count") := [ 1, 1, 2, 2, 3 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 0, 0, 1 ] ),
          ("polar") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] )
        )
      ),
      rec(
        ("dimension") := 1,
        ("level") := "A1pp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1p", ("multiplicity") := 1 ) ] ),
        ("properties") := rec( ("g_matrix_rank") := 0, ("operator_span") := 0, ("splits_first_order") := rec( ) ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 0, 0, 1, 1, 2 ] ),
          ("polar") := rec( ("count") := [ 1, 1, 2, 2, 3 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 0, 0, 1 ] ),
          ("polar") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] )
        )
      ),
      rec(
        ("dimension") := 1,
        ("level") := "A2pp",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A1p", ("multiplicity") := 1 ) ] ),
        ("properties") := rec( ("g_matrix_rank") := 0, ("operator_span") := 0, ("splits_first_order") := rec( ) ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 0, 0, 1, 1, 2 ] ),
          ("polar") := rec( ("count") := [ 1, 1, 2, 2, 3 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 0, 0, 1 ] ),
          ("polar") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 1 ] )
        )
      ),
      rec(
        ("dimension") := 3,
        ("level") := "D(1)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1p", ("multiplicity") := 3 ),
            rec( ("irrep") := "A2p", ("multiplicity") := 2 ),
            rec( ("irrep") := "A1pp", ("multiplicity") := 2 ),
            rec( ("irrep") := "A2pp", ("multiplicity") := 2 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := 0,
          ("g_matrix_rank") := 3,
          ("operator_span") := 6,
          ("splits_first_order") := rec( ("axial") := [ 0, 1, 2 ], ("polar") := [ 0, 1, 2 ] )
        ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 2, 6, 11, 15, 20 ] ),
          ("polar") := rec( ("count") := [ 3, 7, 12, 16, 21 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 2, 4, 3 ] ),
          ("polar") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 3, 4, 2 ] )
        )
      ),
      rec(
        ("dimension") := 5,
        ("level") := "D(2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A1p", ("multiplicity") := 7 ),
            rec( ("irrep") := "A2p", ("multiplicity") := 6 ),
            rec( ("irrep") := "A1pp", ("multiplicity") := 6 ),
            rec( ("irrep") := "A2pp", ("multiplicity") := 6 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := 0,
          ("g_matrix_rank") := 3,
          ("operator_span") := 18,
          ("splits_first_order") := rec( ("axial") := [ 0, 1, 2 ], ("polar") := [ 0, 1, 2 ] )
        ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 6, 18, 31, 43, 56 ] ),
          ("polar") := rec( ("count") := [ 7, 19, 32, 44, 57 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 6, 12, 7 ] ),
          ("polar") := rec( ("denominator") := [ 1, 2 ], ("numerator") := [ 7, 12, 6 ] )
        )
      )
    ]
  ),
  ("orbifold") := rec(
    ("area") := [ 1, 1 ],
    ("cone_points") := [],
    ("cross_cap") := false,
    ("euler_characteristic") := [ 1, 2 ],
    ("generic") := rec( ("orbit") := 0, ("stabilizer_node") := "n00" ),
    ("mirror") := rec(
      ("arcs") := [
        rec( ("orbit") := 1, ("side") := 0, ("stabilizer_node") := "n02" ),
        rec( ("orbit") := 2, ("side") := 1, ("stabilizer_node") := "n03" )
      ],
      ("corners") := [
        rec(
          ("direction") := [ 1, 0, 0 ],
          ("orbit") := 3,
          ("order") := 2,
          ("stabilizer_node") := "n04",
          ("vertex") := 0
        ),
        rec(
          ("direction") := [ -1, 0, 0 ],
          ("orbit") := 3,
          ("order") := 2,
          ("stabilizer_node") := "n04",
          ("vertex") := 1
        )
      ]
    ),
    ("orientable") := false,
    ("orientation_space") := rec(
      ("base") := "rotation/C2#/orbifold",
      ("seifert") := rec(
        ("b") := -2,
        ("base_orientable") := true,
        ("euler_number") := [ 1, 1 ],
        ("fibers") := [
          rec( ("alpha") := 2, ("beta") := 1, ("cone_point") := 0 ),
          rec( ("alpha") := 2, ("beta") := 1, ("cone_point") := 1 )
        ],
        ("first_homology_order") := 4,
        ("genus") := 0
      ),
      ("sheets") := 2
    ),
    ("presentation") := rec(
      ("generators") := [ rec( ("element") := 2, ("side") := 0 ), rec( ("element") := 3, ("side") := 1 ) ],
      ("relators") := [
        rec( ("power") := 2, ("side") := 0, ("word") := [ [ 0, 1 ] ] ),
        rec( ("power") := 2, ("side") := 1, ("word") := [ [ 1, 1 ] ] ),
        rec( ("power") := 2, ("vertex_class") := 0, ("word") := [ [ 1, 1 ], [ 0, 1 ] ] ),
        rec( ("power") := 2, ("vertex_class") := 1, ("word") := [ [ 0, 1 ], [ 1, 1 ] ] )
      ]
    ),
    ("region") := rec(
      ("angles") := [ [ 1, 2 ], [ 1, 2 ] ],
      ("contains") := rec( ("direction") := [ 1, 2, 4 ], ("element") := 0 ),
      ("sides") := [
        rec(
          ("element") := 2,
          ("from") := 0,
          ("kind") := "mirror",
          ("normal") := [ 0, 0, 1 ],
          ("partner") := 0,
          ("sense") := "same",
          ("to") := 1
        ),
        rec(
          ("element") := 3,
          ("from") := 1,
          ("kind") := "mirror",
          ("normal") := [ 0, 1, 0 ],
          ("partner") := 1,
          ("sense") := "same",
          ("to") := 0
        )
      ],
      ("vertex_classes") := [
        rec(
          ("angle_sum") := [ 1, 2 ],
          ("order") := 2,
          ("stratum") := "corner",
          ("vertices") := [ 0 ]
        ),
        rec(
          ("angle_sum") := [ 1, 2 ],
          ("order") := 2,
          ("stratum") := "corner",
          ("vertices") := [ 1 ]
        )
      ],
      ("vertices") := [ [ 1, 0, 0 ], [ -1, 0, 0 ] ]
    ),
    ("surface") := "disk",
    ("symbol") := "rotation/D1h#/group/orbifold"
  ),
  ("permutation_representations") := rec(
    ("actions") := [
      rec(
        ("class_cycle_types") := [ [ [ 1, 4 ] ], [ [ 2, 2 ] ], [ [ 2, 2 ] ], [ [ 2, 2 ] ] ],
        ("cosets") := [ 0, 1, 2, 3 ],
        ("degree") := 4,
        ("fixed_dimension") := 3,
        ("images") := [ [ 0, 1, 2, 3 ], [ 1, 0, 3, 2 ], [ 2, 3, 0, 1 ], [ 3, 2, 1, 0 ] ],
        ("seed") := [ 1, 2, 4 ],
        ("shape") := "rectangle",
        ("subgroup_node") := "n00",
        ("uniform_shapes") := [ "regular polygon" ]
      ),
      rec(
        ("class_cycle_types") := [ [ [ 1, 2 ] ], [ [ 2, 1 ] ], [ [ 1, 2 ] ], [ [ 2, 1 ] ] ],
        ("cosets") := [ 0, 1 ],
        ("degree") := 2,
        ("fixed_dimension") := 2,
        ("images") := [ [ 0, 1 ], [ 1, 0 ], [ 0, 1 ], [ 1, 0 ] ],
        ("seed") := [ 1, 2, 0 ],
        ("shape") := "segment",
        ("subgroup_node") := "n02",
        ("uniform_shapes") := []
      ),
      rec(
        ("class_cycle_types") := [ [ [ 1, 2 ] ], [ [ 2, 1 ] ], [ [ 2, 1 ] ], [ [ 1, 2 ] ] ],
        ("cosets") := [ 0, 1 ],
        ("degree") := 2,
        ("fixed_dimension") := 2,
        ("images") := [ [ 0, 1 ], [ 1, 0 ], [ 1, 0 ], [ 0, 1 ] ],
        ("seed") := [ 1, 0, 2 ],
        ("shape") := "segment",
        ("subgroup_node") := "n03",
        ("uniform_shapes") := []
      ),
      rec(
        ("class_cycle_types") := [ [ [ 1, 1 ] ], [ [ 1, 1 ] ], [ [ 1, 1 ] ], [ [ 1, 1 ] ] ],
        ("cosets") := [ 0 ],
        ("degree") := 1,
        ("fixed_dimension") := 1,
        ("images") := [ [ 0 ], [ 0 ], [ 0 ], [ 0 ] ],
        ("seed") := [ 1, 0, 0 ],
        ("shape") := "point",
        ("subgroup_node") := "n04",
        ("uniform_shapes") := []
      )
    ],
    ("figures") := [
      rec(
        ("class_cycle_types") := [ [ [ 1, 4 ] ], [ [ 2, 2 ] ], [ [ 2, 2 ] ], [ [ 2, 2 ] ] ],
        ("compound") := rec( ("reason") := "not-a-regular-compound", ("value") := fail ),
        ("copies") := [ [ 0 ], [ 1 ], [ 2 ], [ 3 ] ],
        ("copies_per_vertex") := 1,
        ("cosets") := [ 0, 1, 2, 3 ],
        ("degree") := 4,
        ("figure") := rec( ("kind") := "point", ("orbit") := 0, ("vector") := [ 1, 2, 4 ] ),
        ("hands") := [ [ 0, 1 ], [ 2, 3 ] ],
        ("images") := [ [ 0, 1, 2, 3 ], [ 1, 0, 3, 2 ], [ 2, 3, 0, 1 ], [ 3, 2, 1, 0 ] ],
        ("pair_classes") := [
          rec( ("copy") := 0, ("cos") := 1, ("size") := 1 ),
          rec( ("copy") := 1, ("cos") := -19/21, ("size") := 1 ),
          rec( ("copy") := 2, ("cos") := -11/21, ("size") := 1 ),
          rec( ("copy") := 3, ("cos") := 13/21, ("size") := 1 )
        ],
        ("rank") := 4,
        ("site_node") := "n00",
        ("subgroup_node") := "n00",
        ("vertex_shape") := "rectangle",
        ("vertices") := [ [ 1, 2, 4 ], [ 1, -2, -4 ], [ 1, 2, -4 ], [ 1, -2, 4 ] ]
      ),
      rec(
        ("class_cycle_types") := [ [ [ 1, 2 ] ], [ [ 1, 2 ] ], [ [ 2, 1 ] ], [ [ 2, 1 ] ] ],
        ("compound") := rec( ("reason") := "not-a-regular-compound", ("value") := fail ),
        ("copies") := [ [ 0, 1 ], [ 2, 3 ] ],
        ("copies_per_vertex") := 1,
        ("cosets") := [ 0, 2 ],
        ("degree") := 2,
        ("figure") := rec( ("kind") := "line", ("vector") := [ 0, 1, 2 ] ),
        ("hands") := [ [ 0 ], [ 1 ] ],
        ("images") := [ [ 0, 1 ], [ 0, 1 ], [ 1, 0 ], [ 1, 0 ] ],
        ("pair_classes") := [
          rec( ("copy") := 0, ("cos") := 1, ("size") := 1 ),
          rec( ("copy") := 1, ("cos") := 3/5, ("size") := 1 )
        ],
        ("rank") := 2,
        ("site_node") := "n00",
        ("subgroup_node") := "n01",
        ("vertex_shape") := "rectangle",
        ("vertices") := [ [ 0, 1, 2 ], [ 0, -1, -2 ], [ 0, 1, -2 ], [ 0, -1, 2 ] ]
      ),
      rec(
        ("class_cycle_types") := [ [ [ 1, 2 ] ], [ [ 2, 1 ] ], [ [ 1, 2 ] ], [ [ 2, 1 ] ] ],
        ("compound") := rec( ("reason") := "not-a-regular-compound", ("value") := fail ),
        ("copies") := [ [ 0 ], [ 1 ] ],
        ("copies_per_vertex") := 1,
        ("cosets") := [ 0, 1 ],
        ("degree") := 2,
        ("figure") := rec( ("kind") := "point", ("orbit") := 1, ("vector") := [ 1, 2, 0 ] ),
        ("hands") := rec( ("reason") := "one-class-under-the-rotations", ("value") := fail ),
        ("images") := [ [ 0, 1 ], [ 1, 0 ], [ 0, 1 ], [ 1, 0 ] ],
        ("pair_classes") := [
          rec( ("copy") := 0, ("cos") := 1, ("size") := 1 ),
          rec( ("copy") := 1, ("cos") := -3/5, ("size") := 1 )
        ],
        ("rank") := 2,
        ("site_node") := "n02",
        ("subgroup_node") := "n02",
        ("vertex_shape") := "segment",
        ("vertices") := [ [ 1, 2, 0 ], [ 1, -2, 0 ] ]
      ),
      rec(
        ("class_cycle_types") := [ [ [ 1, 2 ] ], [ [ 2, 1 ] ], [ [ 2, 1 ] ], [ [ 1, 2 ] ] ],
        ("compound") := rec( ("reason") := "not-a-regular-compound", ("value") := fail ),
        ("copies") := [ [ 0 ], [ 1 ] ],
        ("copies_per_vertex") := 1,
        ("cosets") := [ 0, 1 ],
        ("degree") := 2,
        ("figure") := rec( ("kind") := "point", ("orbit") := 2, ("vector") := [ 1, 0, 2 ] ),
        ("hands") := rec( ("reason") := "one-class-under-the-rotations", ("value") := fail ),
        ("images") := [ [ 0, 1 ], [ 1, 0 ], [ 1, 0 ], [ 0, 1 ] ],
        ("pair_classes") := [
          rec( ("copy") := 0, ("cos") := 1, ("size") := 1 ),
          rec( ("copy") := 1, ("cos") := -3/5, ("size") := 1 )
        ],
        ("rank") := 2,
        ("site_node") := "n03",
        ("subgroup_node") := "n03",
        ("vertex_shape") := "segment",
        ("vertices") := [ [ 1, 0, 2 ], [ 1, 0, -2 ] ]
      ),
      rec(
        ("class_cycle_types") := [ [ [ 1, 1 ] ], [ [ 1, 1 ] ], [ [ 1, 1 ] ], [ [ 1, 1 ] ] ],
        ("compound") := rec( ("reason") := "not-a-regular-compound", ("value") := fail ),
        ("copies") := [ [ 0 ] ],
        ("copies_per_vertex") := 1,
        ("cosets") := [ 0 ],
        ("degree") := 1,
        ("figure") := rec( ("kind") := "point", ("orbit") := 3, ("vector") := [ 1, 0, 0 ] ),
        ("hands") := rec( ("reason") := "one-class-under-the-rotations", ("value") := fail ),
        ("images") := [ [ 0 ], [ 0 ], [ 0 ], [ 0 ] ],
        ("pair_classes") := [ rec( ("copy") := 0, ("cos") := 1, ("size") := 1 ) ],
        ("rank") := 1,
        ("site_node") := "n04",
        ("subgroup_node") := "n04",
        ("vertex_shape") := rec( ("reason") := "not-a-named-shape", ("value") := fail ),
        ("vertices") := [ [ 1, 0, 0 ] ]
      )
    ],
    ("marks") := rec(
      ("columns") := [ "n00", "n01", "n02", "n03", "n04" ],
      ("rows") := [
        [ 4, 0, 0, 0, 0 ],
        [ 2, 2, 0, 0, 0 ],
        [ 2, 0, 2, 0, 0 ],
        [ 2, 0, 0, 2, 0 ],
        [ 1, 1, 1, 1, 1 ]
      ]
    )
  ),
  ("schema") := "point-group-atlas/group/1",
  ("subduction_basis") := rec(
    ("allowed_m") := rec(
      ("modulus") := 2,
      ("residues") := [
        rec( ("even") := [ 0 ], ("irrep") := "A_1'", ("irrep_id") := "A1p", ("odd") := [ 1 ] ),
        rec( ("even") := [ 0 ], ("irrep") := "A_2'", ("irrep_id") := "A2p", ("odd") := [ 1 ] ),
        rec( ("even") := [ 1 ], ("irrep") := "A_1''", ("irrep_id") := "A1pp", ("odd") := [ 0 ] ),
        rec( ("even") := [ 1 ], ("irrep") := "A_2''", ("irrep_id") := "A2pp", ("odd") := [ 0 ] )
      ]
    ),
    ("closed_form") := rec(
      ("abelian_index") := 2,
      ("abelian_part") := "C_Nh",
      ("cases") := [
        rec(
          ("case") := "chi_m != chi_-m, G abelian",
          ("dim") := 1,
          ("kind") := "single_ket",
          ("vectors") := "|J,m> for the first irrep of a complex pair, (-1)^m |J,m> for its partner (CONVENTIONS.md section 14.1)"
        ),
        rec(
          ("case") := "chi_m != chi_-m, G not abelian",
          ("dim") := 2,
          ("kind") := "partner_pair",
          ("vectors") := "mu = 1: |J,m_1>; mu = 2: c |J,-m_1>, c = +1 or -1, both times i when c != (-1)^m_1 (CONVENTIONS.md section 14.1)"
        ),
        rec(
          ("case") := "chi_m = chi_-m, m > 0",
          ("dim") := 1,
          ("kind") := "pm_pair",
          ("vectors") := "|J,m> + s |J,-m>, s = +1 and s = -1, times i when s != (-1)^m"
        ),
        rec( ("case") := "m = 0", ("dim") := 1, ("kind") := "single_ket", ("vectors") := "|J,0>" )
      ],
      ("flip") := "C_2x",
      ("multiplicity") := [
        rec(
          ("even") := "floor(J/2) + 1",
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("odd") := "floor((J+1)/2)"
        ),
        rec(
          ("even") := "floor(J/2)",
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("odd") := "floor((J+1)/2)"
        ),
        rec(
          ("even") := "floor((J+1)/2)",
          ("irrep") := "A_1''",
          ("irrep_id") := "A1pp",
          ("odd") := "floor(J/2)"
        ),
        rec(
          ("even") := "floor((J+1)/2)",
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("odd") := "floor(J/2) + 1"
        )
      ],
      ("parity_label_map") := rec( ("A_1'") := "A_1''", ("A_1''") := "A_1'", ("A_2'") := "A_2''", ("A_2''") := "A_2'" ),
      ("parity_rule") := "D^(J,-(-1)^J)|G = (D^(J,(-1)^J)|G) (x) det_G: at the other parity a block keeps its kets and its label is multiplied by det_G (parity_label_map); inside a 2-D block the partner order, the sign of mu = 2 and the factor i are set by rule 4 at that parity (CONVENTIONS.md section 14.1)",
      ("self_conjugacy_condition") := "2m = 0 (mod N)",
      ("structure_theorem") := "A = G n C_infh acts diagonally on |J,m>; either G = A (abelian) or [G:A] = 2 with the coset generated by one flip (the field flip, C_2x or sigma_v(xz)) sending m -> -m"
    ),
    ("enumerated") := rec(
      ("J_max") := 10,
      ("J_min") := 0,
      ("block_count") := 121,
      ("blocks") := [
        rec(
          ("J") := 0,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 0,
          ("seed_sign") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 1,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := -1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 1,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 1,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 1 ), rec( ("e") := E(4), ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 1,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 0,
          ("seed_sign") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 0,
          ("seed_sign") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 2,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := 1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 2,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 2,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 2 ), rec( ("e") := -1*E(4), ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 2,
          ("dim") := 1,
          ("irrep") := "A_1''",
          ("irrep_id") := "A1pp",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 1,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 1 ), rec( ("e") := E(4), ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 2,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 1,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := -1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 1,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := -1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 3,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := -1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 1,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 1 ), rec( ("e") := E(4), ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 3,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 3 ), rec( ("e") := E(4), ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("dim") := 1,
          ("irrep") := "A_1''",
          ("irrep_id") := "A1pp",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 2,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 2 ), rec( ("e") := -1*E(4), ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 3,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 0,
          ("seed_sign") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 2,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := 1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 0,
          ("seed_sign") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 2,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := 1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 3,
          ("kind") := "pm_pair",
          ("seed_m") := 4,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 4 ), rec( ("e") := 1, ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 2,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 2 ), rec( ("e") := -1*E(4), ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 4,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 4 ), rec( ("e") := -1*E(4), ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("dim") := 1,
          ("irrep") := "A_1''",
          ("irrep_id") := "A1pp",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 1,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 1 ), rec( ("e") := E(4), ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("dim") := 1,
          ("irrep") := "A_1''",
          ("irrep_id") := "A1pp",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 3,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 3 ), rec( ("e") := E(4), ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 1,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := -1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 4,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 3,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := -1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 1,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := -1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 3,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := -1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 3,
          ("kind") := "pm_pair",
          ("seed_m") := 5,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 5 ), rec( ("e") := -1, ("m") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 1,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 1 ), rec( ("e") := E(4), ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 3,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 3 ), rec( ("e") := E(4), ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 3,
          ("kind") := "pm_pair",
          ("seed_m") := 5,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 5 ), rec( ("e") := E(4), ("m") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("dim") := 1,
          ("irrep") := "A_1''",
          ("irrep_id") := "A1pp",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 2,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 2 ), rec( ("e") := -1*E(4), ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("dim") := 1,
          ("irrep") := "A_1''",
          ("irrep_id") := "A1pp",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 4,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 4 ), rec( ("e") := -1*E(4), ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 0,
          ("seed_sign") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 2,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := 1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 5,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 3,
          ("kind") := "pm_pair",
          ("seed_m") := 4,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 4 ), rec( ("e") := 1, ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 0,
          ("seed_sign") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 2,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := 1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 3,
          ("kind") := "pm_pair",
          ("seed_m") := 4,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 4 ), rec( ("e") := 1, ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 4,
          ("kind") := "pm_pair",
          ("seed_m") := 6,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := 1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 2,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 2 ), rec( ("e") := -1*E(4), ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 4,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 4 ), rec( ("e") := -1*E(4), ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 3,
          ("kind") := "pm_pair",
          ("seed_m") := 6,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 6 ), rec( ("e") := -1*E(4), ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("dim") := 1,
          ("irrep") := "A_1''",
          ("irrep_id") := "A1pp",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 1,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 1 ), rec( ("e") := E(4), ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("dim") := 1,
          ("irrep") := "A_1''",
          ("irrep_id") := "A1pp",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 3,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 3 ), rec( ("e") := E(4), ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("dim") := 1,
          ("irrep") := "A_1''",
          ("irrep_id") := "A1pp",
          ("kappa") := 3,
          ("kind") := "pm_pair",
          ("seed_m") := 5,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 5 ), rec( ("e") := E(4), ("m") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 1,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := -1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 3,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := -1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 6,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 3,
          ("kind") := "pm_pair",
          ("seed_m") := 5,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 5 ), rec( ("e") := -1, ("m") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 1,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := -1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 3,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := -1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 3,
          ("kind") := "pm_pair",
          ("seed_m") := 5,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 5 ), rec( ("e") := -1, ("m") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 4,
          ("kind") := "pm_pair",
          ("seed_m") := 7,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 7 ), rec( ("e") := -1, ("m") := -7 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 1,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 1 ), rec( ("e") := E(4), ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 3,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 3 ), rec( ("e") := E(4), ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 3,
          ("kind") := "pm_pair",
          ("seed_m") := 5,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 5 ), rec( ("e") := E(4), ("m") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 4,
          ("kind") := "pm_pair",
          ("seed_m") := 7,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 7 ), rec( ("e") := E(4), ("m") := -7 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("dim") := 1,
          ("irrep") := "A_1''",
          ("irrep_id") := "A1pp",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 2,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 2 ), rec( ("e") := -1*E(4), ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("dim") := 1,
          ("irrep") := "A_1''",
          ("irrep_id") := "A1pp",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 4,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 4 ), rec( ("e") := -1*E(4), ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("dim") := 1,
          ("irrep") := "A_1''",
          ("irrep_id") := "A1pp",
          ("kappa") := 3,
          ("kind") := "pm_pair",
          ("seed_m") := 6,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 6 ), rec( ("e") := -1*E(4), ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 0,
          ("seed_sign") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 2,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := 1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 3,
          ("kind") := "pm_pair",
          ("seed_m") := 4,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 4 ), rec( ("e") := 1, ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 7,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 4,
          ("kind") := "pm_pair",
          ("seed_m") := 6,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := 1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 0,
          ("seed_sign") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 2,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := 1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 3,
          ("kind") := "pm_pair",
          ("seed_m") := 4,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 4 ), rec( ("e") := 1, ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 4,
          ("kind") := "pm_pair",
          ("seed_m") := 6,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := 1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 5,
          ("kind") := "pm_pair",
          ("seed_m") := 8,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 8 ), rec( ("e") := 1, ("m") := -8 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 2,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 2 ), rec( ("e") := -1*E(4), ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 4,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 4 ), rec( ("e") := -1*E(4), ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 3,
          ("kind") := "pm_pair",
          ("seed_m") := 6,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 6 ), rec( ("e") := -1*E(4), ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 4,
          ("kind") := "pm_pair",
          ("seed_m") := 8,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 8 ), rec( ("e") := -1*E(4), ("m") := -8 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "A_1''",
          ("irrep_id") := "A1pp",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 1,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 1 ), rec( ("e") := E(4), ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "A_1''",
          ("irrep_id") := "A1pp",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 3,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 3 ), rec( ("e") := E(4), ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "A_1''",
          ("irrep_id") := "A1pp",
          ("kappa") := 3,
          ("kind") := "pm_pair",
          ("seed_m") := 5,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 5 ), rec( ("e") := E(4), ("m") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "A_1''",
          ("irrep_id") := "A1pp",
          ("kappa") := 4,
          ("kind") := "pm_pair",
          ("seed_m") := 7,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 7 ), rec( ("e") := E(4), ("m") := -7 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 1,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := -1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 3,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := -1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 3,
          ("kind") := "pm_pair",
          ("seed_m") := 5,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 5 ), rec( ("e") := -1, ("m") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 4,
          ("kind") := "pm_pair",
          ("seed_m") := 7,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 7 ), rec( ("e") := -1, ("m") := -7 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 1,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := -1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 3,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := -1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 3,
          ("kind") := "pm_pair",
          ("seed_m") := 5,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 5 ), rec( ("e") := -1, ("m") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 4,
          ("kind") := "pm_pair",
          ("seed_m") := 7,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 7 ), rec( ("e") := -1, ("m") := -7 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 5,
          ("kind") := "pm_pair",
          ("seed_m") := 9,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 9 ), rec( ("e") := -1, ("m") := -9 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 1,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 1 ), rec( ("e") := E(4), ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 3,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 3 ), rec( ("e") := E(4), ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 3,
          ("kind") := "pm_pair",
          ("seed_m") := 5,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 5 ), rec( ("e") := E(4), ("m") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 4,
          ("kind") := "pm_pair",
          ("seed_m") := 7,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 7 ), rec( ("e") := E(4), ("m") := -7 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 5,
          ("kind") := "pm_pair",
          ("seed_m") := 9,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 9 ), rec( ("e") := E(4), ("m") := -9 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "A_1''",
          ("irrep_id") := "A1pp",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 2,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 2 ), rec( ("e") := -1*E(4), ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "A_1''",
          ("irrep_id") := "A1pp",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 4,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 4 ), rec( ("e") := -1*E(4), ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "A_1''",
          ("irrep_id") := "A1pp",
          ("kappa") := 3,
          ("kind") := "pm_pair",
          ("seed_m") := 6,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 6 ), rec( ("e") := -1*E(4), ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "A_1''",
          ("irrep_id") := "A1pp",
          ("kappa") := 4,
          ("kind") := "pm_pair",
          ("seed_m") := 8,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 8 ), rec( ("e") := -1*E(4), ("m") := -8 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 0,
          ("seed_sign") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 2,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := 1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 3,
          ("kind") := "pm_pair",
          ("seed_m") := 4,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 4 ), rec( ("e") := 1, ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 4,
          ("kind") := "pm_pair",
          ("seed_m") := 6,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := 1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 5,
          ("kind") := "pm_pair",
          ("seed_m") := 8,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 8 ), rec( ("e") := 1, ("m") := -8 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 0,
          ("seed_sign") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 2,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 2 ), rec( ("e") := 1, ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 3,
          ("kind") := "pm_pair",
          ("seed_m") := 4,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 4 ), rec( ("e") := 1, ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 4,
          ("kind") := "pm_pair",
          ("seed_m") := 6,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 6 ), rec( ("e") := 1, ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 5,
          ("kind") := "pm_pair",
          ("seed_m") := 8,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 8 ), rec( ("e") := 1, ("m") := -8 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "A_1'",
          ("irrep_id") := "A1p",
          ("kappa") := 6,
          ("kind") := "pm_pair",
          ("seed_m") := 10,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 10 ), rec( ("e") := 1, ("m") := -10 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 2,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 2 ), rec( ("e") := -1*E(4), ("m") := -2 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 4,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 4 ), rec( ("e") := -1*E(4), ("m") := -4 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 3,
          ("kind") := "pm_pair",
          ("seed_m") := 6,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 6 ), rec( ("e") := -1*E(4), ("m") := -6 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 4,
          ("kind") := "pm_pair",
          ("seed_m") := 8,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 8 ), rec( ("e") := -1*E(4), ("m") := -8 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "A_2'",
          ("irrep_id") := "A2p",
          ("kappa") := 5,
          ("kind") := "pm_pair",
          ("seed_m") := 10,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 10 ), rec( ("e") := -1*E(4), ("m") := -10 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "A_1''",
          ("irrep_id") := "A1pp",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 1,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 1 ), rec( ("e") := E(4), ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "A_1''",
          ("irrep_id") := "A1pp",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 3,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 3 ), rec( ("e") := E(4), ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "A_1''",
          ("irrep_id") := "A1pp",
          ("kappa") := 3,
          ("kind") := "pm_pair",
          ("seed_m") := 5,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 5 ), rec( ("e") := E(4), ("m") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "A_1''",
          ("irrep_id") := "A1pp",
          ("kappa") := 4,
          ("kind") := "pm_pair",
          ("seed_m") := 7,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 7 ), rec( ("e") := E(4), ("m") := -7 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "A_1''",
          ("irrep_id") := "A1pp",
          ("kappa") := 5,
          ("kind") := "pm_pair",
          ("seed_m") := 9,
          ("seed_sign") := 1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := E(4), ("m") := 9 ), rec( ("e") := E(4), ("m") := -9 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 1,
          ("kind") := "pm_pair",
          ("seed_m") := 1,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 1 ), rec( ("e") := -1, ("m") := -1 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 2,
          ("kind") := "pm_pair",
          ("seed_m") := 3,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 3 ), rec( ("e") := -1, ("m") := -3 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 3,
          ("kind") := "pm_pair",
          ("seed_m") := 5,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 5 ), rec( ("e") := -1, ("m") := -5 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 4,
          ("kind") := "pm_pair",
          ("seed_m") := 7,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 7 ), rec( ("e") := -1, ("m") := -7 ) ],
              ("mu") := 1
            )
          ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "A_2''",
          ("irrep_id") := "A2pp",
          ("kappa") := 5,
          ("kind") := "pm_pair",
          ("seed_m") := 9,
          ("seed_sign") := -1,
          ("vectors") := [
            rec(
              ("components") := [ rec( ("e") := 1, ("m") := 9 ), rec( ("e") := -1, ("m") := -9 ) ],
              ("mu") := 1
            )
          ]
        )
      ],
      ("vector_count") := 121
    ),
    ("generating_function") := rec(
      ("denominator") := [ 1, 2 ],
      ("numerators") := [
        rec( ("coefficients") := [ 1 ], ("irrep") := "A_1'", ("irrep_id") := "A1p" ),
        rec( ("coefficients") := [ 0, 1 ], ("irrep") := "A_2'", ("irrep_id") := "A2p" ),
        rec( ("coefficients") := [ 0, 0, 1 ], ("irrep") := "A_1''", ("irrep_id") := "A1pp" ),
        rec( ("coefficients") := [ 0, 1 ], ("irrep") := "A_2''", ("irrep_id") := "A2pp" )
      ]
    ),
    ("status") := "closed-form"
  ),
  ("subduction_embeddings") := rec(
    ("alternative_table_count") := 1,
    ("count") := 5,
    ("embeddings") := [
      rec(
        ("class_size") := 1,
        ("elements") := [ 0 ],
        ("id") := "n00",
        ("monomorphism") := rec(
          ("count") := 1,
          ("determined") := true,
          ("distinct_subductions") := 1,
          ("map") := [ 0 ],
          ("setting") := []
        ),
        ("normal") := true,
        ("normalizer_order") := 4,
        ("subduction") := [
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "A",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "A1p",
            ("terms") := [ rec( ("irrep") := "A", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "A",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "A2p",
            ("terms") := [ rec( ("irrep") := "A", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "A",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "A1pp",
            ("terms") := [ rec( ("irrep") := "A", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "A",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "A2pp",
            ("terms") := [ rec( ("irrep") := "A", ("multiplicity") := 1 ) ]
          )
        ],
        ("subgroup") := rec( ("index") := 4, ("o3_class") := "C1", ("order") := 1, ("schoenflies") := "C_1" ),
        ("transversal") := [ 0, 1, 2, 3 ]
      ),
      rec(
        ("class_size") := 1,
        ("elements") := [ 0, 1 ],
        ("id") := "n01",
        ("monomorphism") := rec(
          ("count") := 1,
          ("determined") := true,
          ("distinct_subductions") := 1,
          ("map") := [ 0, 1 ],
          ("setting") := [
            rec(
              ("g_class") := "C2",
              ("g_index") := 1,
              ("g_symbol") := "C_2",
              ("h_index") := 1,
              ("h_symbol") := "C_2"
            )
          ]
        ),
        ("normal") := true,
        ("normalizer_order") := 4,
        ("subduction") := [
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "A",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "A1p",
            ("terms") := [ rec( ("irrep") := "A", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "B",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "A2p",
            ("terms") := [ rec( ("irrep") := "B", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "A",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "A1pp",
            ("terms") := [ rec( ("irrep") := "A", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "B",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "A2pp",
            ("terms") := [ rec( ("irrep") := "B", ("multiplicity") := 1 ) ]
          )
        ],
        ("subgroup") := rec( ("index") := 2, ("o3_class") := "C2", ("order") := 2, ("schoenflies") := "C_2" ),
        ("transversal") := [ 0, 2 ]
      ),
      rec(
        ("class_size") := 1,
        ("elements") := [ 0, 2 ],
        ("id") := "n02",
        ("monomorphism") := rec(
          ("count") := 1,
          ("determined") := true,
          ("distinct_subductions") := 1,
          ("map") := [ 0, 2 ],
          ("setting") := [
            rec(
              ("g_class") := "sh",
              ("g_index") := 2,
              ("g_symbol") := "sigma_h",
              ("h_index") := 1,
              ("h_symbol") := "sigma_v"
            )
          ]
        ),
        ("normal") := true,
        ("normalizer_order") := 4,
        ("subduction") := [
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "Ap",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "A1p",
            ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "Ap",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "A2p",
            ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "App",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "A1pp",
            ("terms") := [ rec( ("irrep") := "App", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "App",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "A2pp",
            ("terms") := [ rec( ("irrep") := "App", ("multiplicity") := 1 ) ]
          )
        ],
        ("subgroup") := rec( ("index") := 2, ("o3_class") := "C1v", ("order") := 2, ("schoenflies") := "C_1v" ),
        ("transversal") := [ 0, 1 ]
      ),
      rec(
        ("class_size") := 1,
        ("elements") := [ 0, 3 ],
        ("id") := "n03",
        ("monomorphism") := rec(
          ("count") := 1,
          ("determined") := true,
          ("distinct_subductions") := 1,
          ("map") := [ 0, 3 ],
          ("setting") := [
            rec(
              ("g_class") := "sv",
              ("g_index") := 3,
              ("g_symbol") := "sigma_v",
              ("h_index") := 1,
              ("h_symbol") := "sigma_v"
            )
          ]
        ),
        ("normal") := true,
        ("normalizer_order") := 4,
        ("subduction") := [
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "Ap",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "A1p",
            ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "App",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "A2p",
            ("terms") := [ rec( ("irrep") := "App", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "App",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "A1pp",
            ("terms") := [ rec( ("irrep") := "App", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "Ap",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "A2pp",
            ("terms") := [ rec( ("irrep") := "Ap", ("multiplicity") := 1 ) ]
          )
        ],
        ("subgroup") := rec( ("index") := 2, ("o3_class") := "C1v", ("order") := 2, ("schoenflies") := "C_1v" ),
        ("transversal") := [ 0, 1 ]
      ),
      rec(
        ("alternative_settings") := [
          rec(
            ("map") := [ 0, 1, 3, 2 ],
            ("setting") := [
              rec(
                ("g_class") := "C2",
                ("g_index") := 1,
                ("g_symbol") := "C_2",
                ("h_index") := 1,
                ("h_symbol") := "C_2"
              ),
              rec(
                ("g_class") := "sv",
                ("g_index") := 3,
                ("g_symbol") := "sigma_v",
                ("h_index") := 2,
                ("h_symbol") := "sigma_v"
              )
            ],
            ("subduction") := [
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "A1",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "A1p",
                ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "B2",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "A2p",
                ("terms") := [ rec( ("irrep") := "B2", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "A2",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "A1pp",
                ("terms") := [ rec( ("irrep") := "A2", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "B1",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "A2pp",
                ("terms") := [ rec( ("irrep") := "B1", ("multiplicity") := 1 ) ]
              )
            ]
          )
        ],
        ("class_size") := 1,
        ("elements") := [ 0, 1, 2, 3 ],
        ("id") := "n04",
        ("monomorphism") := rec(
          ("count") := 2,
          ("determined") := false,
          ("distinct_subductions") := 2,
          ("map") := [ 0, 1, 2, 3 ],
          ("setting") := [
            rec(
              ("g_class") := "C2",
              ("g_index") := 1,
              ("g_symbol") := "C_2",
              ("h_index") := 1,
              ("h_symbol") := "C_2"
            ),
            rec(
              ("g_class") := "sh",
              ("g_index") := 2,
              ("g_symbol") := "sigma_h",
              ("h_index") := 2,
              ("h_symbol") := "sigma_v"
            )
          ]
        ),
        ("normal") := true,
        ("normalizer_order") := 4,
        ("subduction") := [
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "A1",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "A1p",
            ("terms") := [ rec( ("irrep") := "A1", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "B1",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "A2p",
            ("terms") := [ rec( ("irrep") := "B1", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "A2",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "A1pp",
            ("terms") := [ rec( ("irrep") := "A2", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "B2",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "A2pp",
            ("terms") := [ rec( ("irrep") := "B2", ("multiplicity") := 1 ) ]
          )
        ],
        ("subgroup") := rec( ("index") := 1, ("o3_class") := "C2v", ("order") := 4, ("schoenflies") := "C_2v" ),
        ("transversal") := [ 0 ]
      )
    ],
    ("embeddings_with_alternative_settings") := 1
  ),
  ("subduction_o3") := rec(
    ("J_max_tabulated") := 20,
    ("domain") := "integer J",
    ("embedding") := rec( ("id") := "D_1h/standard" ),
    ("parities") := rec(
      ("g") := rec(
        ("increment") := rec( ("A1p") := 1, ("A1pp") := 1, ("A2p") := 1, ("A2pp") := 1 ),
        ("residues") := [
          rec( ("A1p") := 1, ("A1pp") := 0, ("A2p") := 0, ("A2pp") := 0 ),
          rec( ("A1p") := 0, ("A1pp") := 1, ("A2p") := 1, ("A2pp") := 1 )
        ],
        ("table") := [
          rec( ("A1p") := 1, ("A1pp") := 0, ("A2p") := 0, ("A2pp") := 0 ),
          rec( ("A1p") := 0, ("A1pp") := 1, ("A2p") := 1, ("A2pp") := 1 ),
          rec( ("A1p") := 2, ("A1pp") := 1, ("A2p") := 1, ("A2pp") := 1 ),
          rec( ("A1p") := 1, ("A1pp") := 2, ("A2p") := 2, ("A2pp") := 2 ),
          rec( ("A1p") := 3, ("A1pp") := 2, ("A2p") := 2, ("A2pp") := 2 ),
          rec( ("A1p") := 2, ("A1pp") := 3, ("A2p") := 3, ("A2pp") := 3 ),
          rec( ("A1p") := 4, ("A1pp") := 3, ("A2p") := 3, ("A2pp") := 3 ),
          rec( ("A1p") := 3, ("A1pp") := 4, ("A2p") := 4, ("A2pp") := 4 ),
          rec( ("A1p") := 5, ("A1pp") := 4, ("A2p") := 4, ("A2pp") := 4 ),
          rec( ("A1p") := 4, ("A1pp") := 5, ("A2p") := 5, ("A2pp") := 5 ),
          rec( ("A1p") := 6, ("A1pp") := 5, ("A2p") := 5, ("A2pp") := 5 ),
          rec( ("A1p") := 5, ("A1pp") := 6, ("A2p") := 6, ("A2pp") := 6 ),
          rec( ("A1p") := 7, ("A1pp") := 6, ("A2p") := 6, ("A2pp") := 6 ),
          rec( ("A1p") := 6, ("A1pp") := 7, ("A2p") := 7, ("A2pp") := 7 ),
          rec( ("A1p") := 8, ("A1pp") := 7, ("A2p") := 7, ("A2pp") := 7 ),
          rec( ("A1p") := 7, ("A1pp") := 8, ("A2p") := 8, ("A2pp") := 8 ),
          rec( ("A1p") := 9, ("A1pp") := 8, ("A2p") := 8, ("A2pp") := 8 ),
          rec( ("A1p") := 8, ("A1pp") := 9, ("A2p") := 9, ("A2pp") := 9 ),
          rec( ("A1p") := 10, ("A1pp") := 9, ("A2p") := 9, ("A2pp") := 9 ),
          rec( ("A1p") := 9, ("A1pp") := 10, ("A2p") := 10, ("A2pp") := 10 ),
          rec( ("A1p") := 11, ("A1pp") := 10, ("A2p") := 10, ("A2pp") := 10 )
        ]
      ),
      ("u") := rec(
        ("increment") := rec( ("A1p") := 1, ("A1pp") := 1, ("A2p") := 1, ("A2pp") := 1 ),
        ("residues") := [
          rec( ("A1p") := 0, ("A1pp") := 1, ("A2p") := 0, ("A2pp") := 0 ),
          rec( ("A1p") := 1, ("A1pp") := 0, ("A2p") := 1, ("A2pp") := 1 )
        ],
        ("table") := [
          rec( ("A1p") := 0, ("A1pp") := 1, ("A2p") := 0, ("A2pp") := 0 ),
          rec( ("A1p") := 1, ("A1pp") := 0, ("A2p") := 1, ("A2pp") := 1 ),
          rec( ("A1p") := 1, ("A1pp") := 2, ("A2p") := 1, ("A2pp") := 1 ),
          rec( ("A1p") := 2, ("A1pp") := 1, ("A2p") := 2, ("A2pp") := 2 ),
          rec( ("A1p") := 2, ("A1pp") := 3, ("A2p") := 2, ("A2pp") := 2 ),
          rec( ("A1p") := 3, ("A1pp") := 2, ("A2p") := 3, ("A2pp") := 3 ),
          rec( ("A1p") := 3, ("A1pp") := 4, ("A2p") := 3, ("A2pp") := 3 ),
          rec( ("A1p") := 4, ("A1pp") := 3, ("A2p") := 4, ("A2pp") := 4 ),
          rec( ("A1p") := 4, ("A1pp") := 5, ("A2p") := 4, ("A2pp") := 4 ),
          rec( ("A1p") := 5, ("A1pp") := 4, ("A2p") := 5, ("A2pp") := 5 ),
          rec( ("A1p") := 5, ("A1pp") := 6, ("A2p") := 5, ("A2pp") := 5 ),
          rec( ("A1p") := 6, ("A1pp") := 5, ("A2p") := 6, ("A2pp") := 6 ),
          rec( ("A1p") := 6, ("A1pp") := 7, ("A2p") := 6, ("A2pp") := 6 ),
          rec( ("A1p") := 7, ("A1pp") := 6, ("A2p") := 7, ("A2pp") := 7 ),
          rec( ("A1p") := 7, ("A1pp") := 8, ("A2p") := 7, ("A2pp") := 7 ),
          rec( ("A1p") := 8, ("A1pp") := 7, ("A2p") := 8, ("A2pp") := 8 ),
          rec( ("A1p") := 8, ("A1pp") := 9, ("A2p") := 8, ("A2pp") := 8 ),
          rec( ("A1p") := 9, ("A1pp") := 8, ("A2p") := 9, ("A2pp") := 9 ),
          rec( ("A1p") := 9, ("A1pp") := 10, ("A2p") := 9, ("A2pp") := 9 ),
          rec( ("A1p") := 10, ("A1pp") := 9, ("A2p") := 10, ("A2pp") := 10 ),
          rec( ("A1p") := 10, ("A1pp") := 11, ("A2p") := 10, ("A2pp") := 10 )
        ]
      )
    ),
    ("period") := 2
  ),
  ("subgroup_lattice") := rec(
    ("counts") := rec(
      ("g_classes") := 5,
      ("g_classes_by_order") := rec( ("1") := 1, ("2") := 3, ("4") := 1 ),
      ("o3_classes") := 4,
      ("o3_classes_by_order") := rec( ("1") := 1, ("2") := 2, ("4") := 1 ),
      ("subgroups") := 5
    ),
    ("edges") := [
      rec(
        ("embeddings_in_upper") := 1,
        ("index") := 2,
        ("lower") := "n00",
        ("upper") := "n01",
        ("witness") := rec(
          ("conjugator") := 0,
          ("conjugator_symbol") := "E",
          ("lower_elements") := [ 0 ],
          ("lower_poles") := [ rec( ("kind") := "none" ) ],
          ("lower_symbols") := [ "E" ],
          ("upper_elements") := [ 0, 1 ]
        )
      ),
      rec(
        ("embeddings_in_upper") := 1,
        ("index") := 2,
        ("lower") := "n00",
        ("upper") := "n02",
        ("witness") := rec(
          ("conjugator") := 0,
          ("conjugator_symbol") := "E",
          ("lower_elements") := [ 0 ],
          ("lower_poles") := [ rec( ("kind") := "none" ) ],
          ("lower_symbols") := [ "E" ],
          ("upper_elements") := [ 0, 2 ]
        )
      ),
      rec(
        ("embeddings_in_upper") := 1,
        ("index") := 2,
        ("lower") := "n00",
        ("upper") := "n03",
        ("witness") := rec(
          ("conjugator") := 0,
          ("conjugator_symbol") := "E",
          ("lower_elements") := [ 0 ],
          ("lower_poles") := [ rec( ("kind") := "none" ) ],
          ("lower_symbols") := [ "E" ],
          ("upper_elements") := [ 0, 3 ]
        )
      ),
      rec(
        ("embeddings_in_upper") := 1,
        ("index") := 2,
        ("lower") := "n01",
        ("upper") := "n04",
        ("witness") := rec(
          ("conjugator") := 0,
          ("conjugator_symbol") := "E",
          ("lower_elements") := [ 0, 1 ],
          ("lower_poles") := [
            rec( ("kind") := "none" ),
            rec( ("cartesian") := [ 1, 0, 0 ], ("kind") := "axis" )
          ],
          ("lower_symbols") := [ "E", "C_2" ],
          ("upper_elements") := [ 0, 1, 2, 3 ]
        )
      ),
      rec(
        ("embeddings_in_upper") := 1,
        ("index") := 2,
        ("lower") := "n02",
        ("upper") := "n04",
        ("witness") := rec(
          ("conjugator") := 0,
          ("conjugator_symbol") := "E",
          ("lower_elements") := [ 0, 2 ],
          ("lower_poles") := [
            rec( ("kind") := "none" ),
            rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "plane_normal" )
          ],
          ("lower_symbols") := [ "E", "sigma_h" ],
          ("upper_elements") := [ 0, 1, 2, 3 ]
        )
      ),
      rec(
        ("embeddings_in_upper") := 1,
        ("index") := 2,
        ("lower") := "n03",
        ("upper") := "n04",
        ("witness") := rec(
          ("conjugator") := 0,
          ("conjugator_symbol") := "E",
          ("lower_elements") := [ 0, 3 ],
          ("lower_poles") := [
            rec( ("kind") := "none" ),
            rec( ("cartesian") := [ 0, 1, 0 ], ("kind") := "plane_normal" )
          ],
          ("lower_symbols") := [ "E", "sigma_v" ],
          ("upper_elements") := [ 0, 1, 2, 3 ]
        )
      )
    ],
    ("nodes") := [
      rec(
        ("centralizer") := rec( ("elements") := [ 0, 1, 2, 3 ], ("node") := "n04" ),
        ("class_size") := 1,
        ("embedding") := rec(
          ("kind") := "G-conjugacy class of subgroups",
          ("members") := [
            rec( ("conjugator") := 0, ("conjugator_symbol") := "E", ("elements") := [ 0 ] )
          ],
          ("representative") := rec(
            ("class_ids") := [ "E" ],
            ("elements") := [ 0 ],
            ("poles") := [ rec( ("kind") := "none" ) ],
            ("symbols") := [ "E" ]
          )
        ),
        ("id") := "n00",
        ("index") := 4,
        ("normal") := true,
        ("normalizer") := rec( ("elements") := [ 0, 1, 2, 3 ], ("node") := "n04" ),
        ("normalizer_order") := 4,
        ("o3_class") := "C1",
        ("o3_schoenflies") := "C_1",
        ("order") := 1
      ),
      rec(
        ("centralizer") := rec( ("elements") := [ 0, 1, 2, 3 ], ("node") := "n04" ),
        ("class_size") := 1,
        ("embedding") := rec(
          ("kind") := "G-conjugacy class of subgroups",
          ("members") := [
            rec( ("conjugator") := 0, ("conjugator_symbol") := "E", ("elements") := [ 0, 1 ] )
          ],
          ("representative") := rec(
            ("class_ids") := [ "C2", "E" ],
            ("elements") := [ 0, 1 ],
            ("poles") := [
              rec( ("kind") := "none" ),
              rec( ("cartesian") := [ 1, 0, 0 ], ("kind") := "axis" )
            ],
            ("symbols") := [ "E", "C_2" ]
          )
        ),
        ("id") := "n01",
        ("index") := 2,
        ("normal") := true,
        ("normalizer") := rec( ("elements") := [ 0, 1, 2, 3 ], ("node") := "n04" ),
        ("normalizer_order") := 4,
        ("o3_class") := "C2",
        ("o3_schoenflies") := "C_2",
        ("order") := 2
      ),
      rec(
        ("centralizer") := rec( ("elements") := [ 0, 1, 2, 3 ], ("node") := "n04" ),
        ("class_size") := 1,
        ("embedding") := rec(
          ("kind") := "G-conjugacy class of subgroups",
          ("members") := [
            rec( ("conjugator") := 0, ("conjugator_symbol") := "E", ("elements") := [ 0, 2 ] )
          ],
          ("representative") := rec(
            ("class_ids") := [ "E", "sh" ],
            ("elements") := [ 0, 2 ],
            ("poles") := [
              rec( ("kind") := "none" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "plane_normal" )
            ],
            ("symbols") := [ "E", "sigma_h" ]
          )
        ),
        ("id") := "n02",
        ("index") := 2,
        ("normal") := true,
        ("normalizer") := rec( ("elements") := [ 0, 1, 2, 3 ], ("node") := "n04" ),
        ("normalizer_order") := 4,
        ("o3_class") := "C1v",
        ("o3_schoenflies") := "C_s",
        ("order") := 2
      ),
      rec(
        ("centralizer") := rec( ("elements") := [ 0, 1, 2, 3 ], ("node") := "n04" ),
        ("class_size") := 1,
        ("embedding") := rec(
          ("kind") := "G-conjugacy class of subgroups",
          ("members") := [
            rec( ("conjugator") := 0, ("conjugator_symbol") := "E", ("elements") := [ 0, 3 ] )
          ],
          ("representative") := rec(
            ("class_ids") := [ "E", "sv" ],
            ("elements") := [ 0, 3 ],
            ("poles") := [
              rec( ("kind") := "none" ),
              rec( ("cartesian") := [ 0, 1, 0 ], ("kind") := "plane_normal" )
            ],
            ("symbols") := [ "E", "sigma_v" ]
          )
        ),
        ("id") := "n03",
        ("index") := 2,
        ("normal") := true,
        ("normalizer") := rec( ("elements") := [ 0, 1, 2, 3 ], ("node") := "n04" ),
        ("normalizer_order") := 4,
        ("o3_class") := "C1v",
        ("o3_schoenflies") := "C_s",
        ("order") := 2
      ),
      rec(
        ("centralizer") := rec( ("elements") := [ 0, 1, 2, 3 ], ("node") := "n04" ),
        ("class_size") := 1,
        ("embedding") := rec(
          ("kind") := "G-conjugacy class of subgroups",
          ("members") := [
            rec( ("conjugator") := 0, ("conjugator_symbol") := "E", ("elements") := [ 0, 1, 2, 3 ] )
          ],
          ("representative") := rec(
            ("class_ids") := [ "C2", "E", "sh", "sv" ],
            ("elements") := [ 0, 1, 2, 3 ],
            ("poles") := [
              rec( ("kind") := "none" ),
              rec( ("cartesian") := [ 1, 0, 0 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "plane_normal" ),
              rec( ("cartesian") := [ 0, 1, 0 ], ("kind") := "plane_normal" )
            ],
            ("symbols") := [ "E", "C_2", "sigma_h", "sigma_v" ]
          )
        ),
        ("id") := "n04",
        ("index") := 1,
        ("normal") := true,
        ("normalizer") := rec( ("elements") := [ 0, 1, 2, 3 ], ("node") := "n04" ),
        ("normalizer_order") := 4,
        ("o3_class") := "C2v",
        ("o3_schoenflies") := "C_2v",
        ("order") := 4
      )
    ]
  ),
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 5, ("1,3") := 9, ("2,1") := 5, ("2,2") := 12, ("3,1") := 9 ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 5, ("1,3") := 7, ("2,1") := 3, ("2,2") := 12, ("3,1") := 7 ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 3, ("1,3") := 9, ("2,1") := 3, ("2,2") := 12, ("3,1") := 9 ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "A1p",
      ("series") := rec(
        ("axial") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("polar") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 5, ("1,3") := 9, ("2,1") := 5, ("2,2") := 12, ("3,1") := 9 ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 5, ("1,3") := 7, ("2,1") := 3, ("2,2") := 12, ("3,1") := 7 ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 3, ("1,3") := 9, ("2,1") := 3, ("2,2") := 12, ("3,1") := 9 ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "A2p",
      ("series") := rec(
        ("axial") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("polar") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 5, ("1,3") := 9, ("2,1") := 5, ("2,2") := 12, ("3,1") := 9 ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 5, ("1,3") := 7, ("2,1") := 3, ("2,2") := 12, ("3,1") := 7 ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 3, ("1,3") := 9, ("2,1") := 3, ("2,2") := 12, ("3,1") := 9 ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "A1pp",
      ("series") := rec(
        ("axial") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("polar") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 5, ("1,3") := 9, ("2,1") := 5, ("2,2") := 12, ("3,1") := 9 ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 2, ("1,2") := 5, ("1,3") := 7, ("2,1") := 3, ("2,2") := 12, ("3,1") := 7 ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 3, ("1,3") := 9, ("2,1") := 3, ("2,2") := 12, ("3,1") := 9 ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "A2pp",
      ("series") := rec(
        ("axial") := rec( ("denominator") := [ 2, 2, 2 ], ("numerator") := [ 1, 0, 0, 1 ] ),
        ("polar") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 21,
            ("1,2") := 41,
            ("1,3") := 69,
            ("2,1") := 41,
            ("2,2") := 84,
            ("3,1") := 69
          ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 20,
            ("1,2") := 41,
            ("1,3") := 67,
            ("2,1") := 39,
            ("2,2") := 84,
            ("3,1") := 67
          ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 21,
            ("1,2") := 39,
            ("1,3") := 69,
            ("2,1") := 39,
            ("2,2") := 84,
            ("3,1") := 69
          ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "D(1)",
      ("series") := rec(
        ("axial") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 3, 3, 3 ] ),
        ("polar") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 3, 4, 2 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 57,
            ("1,2") := 113,
            ("1,3") := 189,
            ("2,1") := 113,
            ("2,2") := 228,
            ("3,1") := 189
          ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 56,
            ("1,2") := 113,
            ("1,3") := 187,
            ("2,1") := 111,
            ("2,2") := 228,
            ("3,1") := 187
          ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 57,
            ("1,2") := 111,
            ("1,3") := 189,
            ("2,1") := 111,
            ("2,2") := 228,
            ("3,1") := 189
          ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "D(2)",
      ("series") := rec(
        ("axial") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 7, 11, 7 ] ),
        ("polar") := rec( ("denominator") := [ 1, 2, 2 ], ("numerator") := [ 7, 12, 6 ] )
      )
    )
  ]
);
