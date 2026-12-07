# C6 (C_6): data/json/C6.json as a GAP record.
# Matrices act on row vectors and a product applies its left factor first (CONVENTIONS.md, section 4.3, for column vectors).
o3t := rec(
  ("cartesian_tensors") := rec(
    ("functions") := [
      rec(
        ("J") := 0,
        ("irreps") := [ "A" ],
        ("kind") := "polar",
        ("name") := "s",
        ("poly") := rec( ("0,0,0") := 1 ),
        ("set") := "s",
        ("single_irrep") := true,
        ("space") := "polar-0"
      ),
      rec(
        ("J") := 1,
        ("irreps") := [ "1E1", "2E1" ],
        ("kind") := "polar",
        ("name") := "p_x",
        ("poly") := rec( ("1,0,0") := 1 ),
        ("set") := "p",
        ("single_irrep") := false,
        ("space") := "polar-1"
      ),
      rec(
        ("J") := 1,
        ("irreps") := [ "1E1", "2E1" ],
        ("kind") := "polar",
        ("name") := "p_y",
        ("poly") := rec( ("0,1,0") := 1 ),
        ("set") := "p",
        ("single_irrep") := false,
        ("space") := "polar-1"
      ),
      rec(
        ("J") := 1,
        ("irreps") := [ "A" ],
        ("kind") := "polar",
        ("name") := "p_z",
        ("poly") := rec( ("0,0,1") := 1 ),
        ("set") := "p",
        ("single_irrep") := true,
        ("space") := "polar-1"
      ),
      rec(
        ("J") := 2,
        ("irreps") := [ "A" ],
        ("kind") := "polar",
        ("name") := "d_z2",
        ("poly") := rec( ("0,0,2") := 2, ("0,2,0") := -1, ("2,0,0") := -1 ),
        ("set") := "d",
        ("single_irrep") := true,
        ("space") := "polar-2"
      ),
      rec(
        ("J") := 2,
        ("irreps") := [ "1E2", "2E2" ],
        ("kind") := "polar",
        ("name") := "d_x2-y2",
        ("poly") := rec( ("0,2,0") := -1, ("2,0,0") := 1 ),
        ("set") := "d",
        ("single_irrep") := false,
        ("space") := "polar-2"
      ),
      rec(
        ("J") := 2,
        ("irreps") := [ "1E2", "2E2" ],
        ("kind") := "polar",
        ("name") := "d_xy",
        ("poly") := rec( ("1,1,0") := 1 ),
        ("set") := "d",
        ("single_irrep") := false,
        ("space") := "polar-2"
      ),
      rec(
        ("J") := 2,
        ("irreps") := [ "1E1", "2E1" ],
        ("kind") := "polar",
        ("name") := "d_yz",
        ("poly") := rec( ("0,1,1") := 1 ),
        ("set") := "d",
        ("single_irrep") := false,
        ("space") := "polar-2"
      ),
      rec(
        ("J") := 2,
        ("irreps") := [ "1E1", "2E1" ],
        ("kind") := "polar",
        ("name") := "d_zx",
        ("poly") := rec( ("1,0,1") := 1 ),
        ("set") := "d",
        ("single_irrep") := false,
        ("space") := "polar-2"
      ),
      rec(
        ("J") := 3,
        ("irreps") := [ "A" ],
        ("kind") := "polar",
        ("name") := "f_z3",
        ("poly") := rec( ("0,0,3") := 2, ("0,2,1") := -3, ("2,0,1") := -3 ),
        ("set") := "f",
        ("single_irrep") := true,
        ("space") := "polar-3"
      ),
      rec(
        ("J") := 3,
        ("irreps") := [ "1E1", "2E1" ],
        ("kind") := "polar",
        ("name") := "f_xz2",
        ("poly") := rec( ("1,0,2") := 4, ("1,2,0") := -1, ("3,0,0") := -1 ),
        ("set") := "f",
        ("single_irrep") := false,
        ("space") := "polar-3"
      ),
      rec(
        ("J") := 3,
        ("irreps") := [ "1E1", "2E1" ],
        ("kind") := "polar",
        ("name") := "f_yz2",
        ("poly") := rec( ("0,1,2") := 4, ("0,3,0") := -1, ("2,1,0") := -1 ),
        ("set") := "f",
        ("single_irrep") := false,
        ("space") := "polar-3"
      ),
      rec(
        ("J") := 3,
        ("irreps") := [ "1E2", "2E2" ],
        ("kind") := "polar",
        ("name") := "f_z(x2-y2)",
        ("poly") := rec( ("0,2,1") := -1, ("2,0,1") := 1 ),
        ("set") := "f",
        ("single_irrep") := false,
        ("space") := "polar-3"
      ),
      rec(
        ("J") := 3,
        ("irreps") := [ "1E2", "2E2" ],
        ("kind") := "polar",
        ("name") := "f_xyz",
        ("poly") := rec( ("1,1,1") := 1 ),
        ("set") := "f",
        ("single_irrep") := false,
        ("space") := "polar-3"
      ),
      rec(
        ("J") := 3,
        ("irreps") := [ "B" ],
        ("kind") := "polar",
        ("name") := "f_x(x2-3y2)",
        ("poly") := rec( ("1,2,0") := -3, ("3,0,0") := 1 ),
        ("set") := "f",
        ("single_irrep") := true,
        ("space") := "polar-3"
      ),
      rec(
        ("J") := 3,
        ("irreps") := [ "B" ],
        ("kind") := "polar",
        ("name") := "f_y(3x2-y2)",
        ("poly") := rec( ("0,3,0") := -1, ("2,1,0") := 3 ),
        ("set") := "f",
        ("single_irrep") := true,
        ("space") := "polar-3"
      ),
      rec(
        ("J") := 1,
        ("irreps") := [ "1E1", "2E1" ],
        ("kind") := "axial",
        ("name") := "R_x",
        ("poly") := rec( ("1,0,0") := 1 ),
        ("set") := "axial",
        ("single_irrep") := false,
        ("space") := "axial-1"
      ),
      rec(
        ("J") := 1,
        ("irreps") := [ "1E1", "2E1" ],
        ("kind") := "axial",
        ("name") := "R_y",
        ("poly") := rec( ("0,1,0") := 1 ),
        ("set") := "axial",
        ("single_irrep") := false,
        ("space") := "axial-1"
      ),
      rec(
        ("J") := 1,
        ("irreps") := [ "A" ],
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
            ("irrep") := "A",
            ("multiplicity") := 1
          )
        ],
        ("dim") := 1,
        ("harmonic_dim") := 1,
        ("id") := "polar-0",
        ("kind") := "polar",
        ("multiplicities") := rec( ("A") := 1 ),
        ("rank") := 0
      ),
      rec(
        ("blocks") := [
          rec(
            ("basis") := [ rec( ("0,0,1") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q",
            ("irrep") := "A",
            ("multiplicity") := 1
          ),
          rec(
            ("basis") := [ rec( ("0,1,0") := E(4), ("1,0,0") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q(zeta)",
            ("irrep") := "1E1",
            ("multiplicity") := 1
          ),
          rec(
            ("basis") := [ rec( ("0,1,0") := -1*E(4), ("1,0,0") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q(zeta)",
            ("irrep") := "2E1",
            ("multiplicity") := 1
          )
        ],
        ("dim") := 3,
        ("harmonic_dim") := 3,
        ("id") := "polar-1",
        ("kind") := "polar",
        ("multiplicities") := rec( ("1E1") := 1, ("2E1") := 1, ("A") := 1 ),
        ("rank") := 1
      ),
      rec(
        ("blocks") := [
          rec(
            ("basis") := [ rec( ("0,2,0") := 1, ("2,0,0") := 1 ), rec( ("0,0,2") := 1 ) ],
            ("dim") := 2,
            ("field") := "Q",
            ("irrep") := "A",
            ("multiplicity") := 2
          ),
          rec(
            ("basis") := [ rec( ("0,1,1") := E(4), ("1,0,1") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q(zeta)",
            ("irrep") := "1E1",
            ("multiplicity") := 1
          ),
          rec(
            ("basis") := [ rec( ("0,1,1") := -1*E(4), ("1,0,1") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q(zeta)",
            ("irrep") := "2E1",
            ("multiplicity") := 1
          ),
          rec(
            ("basis") := [ rec( ("0,2,0") := -1, ("1,1,0") := 2*E(4), ("2,0,0") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q(zeta)",
            ("irrep") := "1E2",
            ("multiplicity") := 1
          ),
          rec(
            ("basis") := [ rec( ("0,2,0") := -1, ("1,1,0") := -2*E(4), ("2,0,0") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q(zeta)",
            ("irrep") := "2E2",
            ("multiplicity") := 1
          )
        ],
        ("dim") := 6,
        ("harmonic_dim") := 5,
        ("id") := "polar-2",
        ("kind") := "polar",
        ("multiplicities") := rec( ("1E1") := 1, ("1E2") := 1, ("2E1") := 1, ("2E2") := 1, ("A") := 2 ),
        ("rank") := 2
      ),
      rec(
        ("blocks") := [
          rec(
            ("basis") := [ rec( ("0,2,1") := 1, ("2,0,1") := 1 ), rec( ("0,0,3") := 1 ) ],
            ("dim") := 2,
            ("field") := "Q",
            ("irrep") := "A",
            ("multiplicity") := 2
          ),
          rec(
            ("basis") := [ rec( ("1,2,0") := -3, ("3,0,0") := 1 ), rec( ("0,3,0") := -1, ("2,1,0") := 3 ) ],
            ("dim") := 2,
            ("field") := "Q",
            ("irrep") := "B",
            ("multiplicity") := 2
          ),
          rec(
            ("basis") := [
              rec( ("0,3,0") := E(4), ("1,2,0") := 1, ("2,1,0") := E(4), ("3,0,0") := 1 ),
              rec( ("0,1,2") := E(4), ("1,0,2") := 1 )
            ],
            ("dim") := 2,
            ("field") := "Q(zeta)",
            ("irrep") := "1E1",
            ("multiplicity") := 2
          ),
          rec(
            ("basis") := [
              rec( ("0,3,0") := -1*E(4), ("1,2,0") := 1, ("2,1,0") := -1*E(4), ("3,0,0") := 1 ),
              rec( ("0,1,2") := -1*E(4), ("1,0,2") := 1 )
            ],
            ("dim") := 2,
            ("field") := "Q(zeta)",
            ("irrep") := "2E1",
            ("multiplicity") := 2
          ),
          rec(
            ("basis") := [ rec( ("0,2,1") := -1, ("1,1,1") := 2*E(4), ("2,0,1") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q(zeta)",
            ("irrep") := "1E2",
            ("multiplicity") := 1
          ),
          rec(
            ("basis") := [ rec( ("0,2,1") := -1, ("1,1,1") := -2*E(4), ("2,0,1") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q(zeta)",
            ("irrep") := "2E2",
            ("multiplicity") := 1
          )
        ],
        ("dim") := 10,
        ("harmonic_dim") := 7,
        ("id") := "polar-3",
        ("kind") := "polar",
        ("multiplicities") := rec( ("1E1") := 2, ("1E2") := 1, ("2E1") := 2, ("2E2") := 1, ("A") := 2, ("B") := 2 ),
        ("rank") := 3
      ),
      rec(
        ("blocks") := [
          rec(
            ("basis") := [
              rec( ("0,4,0") := 1, ("2,2,0") := 2, ("4,0,0") := 1 ),
              rec( ("0,2,2") := 1, ("2,0,2") := 1 ),
              rec( ("0,0,4") := 1 )
            ],
            ("dim") := 3,
            ("field") := "Q",
            ("irrep") := "A",
            ("multiplicity") := 3
          ),
          rec(
            ("basis") := [ rec( ("1,2,1") := -3, ("3,0,1") := 1 ), rec( ("0,3,1") := -1, ("2,1,1") := 3 ) ],
            ("dim") := 2,
            ("field") := "Q",
            ("irrep") := "B",
            ("multiplicity") := 2
          ),
          rec(
            ("basis") := [
              rec( ("0,3,1") := E(4), ("1,2,1") := 1, ("2,1,1") := E(4), ("3,0,1") := 1 ),
              rec( ("0,1,3") := E(4), ("1,0,3") := 1 )
            ],
            ("dim") := 2,
            ("field") := "Q(zeta)",
            ("irrep") := "1E1",
            ("multiplicity") := 2
          ),
          rec(
            ("basis") := [
              rec( ("0,3,1") := -1*E(4), ("1,2,1") := 1, ("2,1,1") := -1*E(4), ("3,0,1") := 1 ),
              rec( ("0,1,3") := -1*E(4), ("1,0,3") := 1 )
            ],
            ("dim") := 2,
            ("field") := "Q(zeta)",
            ("irrep") := "2E1",
            ("multiplicity") := 2
          ),
          rec(
            ("basis") := [
              rec( ("0,4,0") := -1, ("1,3,0") := 8*E(4), ("2,2,0") := -6, ("4,0,0") := 3 ),
              rec( ("0,4,0") := E(4), ("1,3,0") := -1, ("2,2,0") := -3*E(4), ("3,1,0") := 3 ),
              rec( ("0,2,2") := -1, ("1,1,2") := 2*E(4), ("2,0,2") := 1 )
            ],
            ("dim") := 3,
            ("field") := "Q(zeta)",
            ("irrep") := "1E2",
            ("multiplicity") := 3
          ),
          rec(
            ("basis") := [
              rec( ("0,4,0") := -1, ("1,3,0") := -8*E(4), ("2,2,0") := -6, ("4,0,0") := 3 ),
              rec( ("0,4,0") := -1*E(4), ("1,3,0") := -1, ("2,2,0") := 3*E(4), ("3,1,0") := 3 ),
              rec( ("0,2,2") := -1, ("1,1,2") := -2*E(4), ("2,0,2") := 1 )
            ],
            ("dim") := 3,
            ("field") := "Q(zeta)",
            ("irrep") := "2E2",
            ("multiplicity") := 3
          )
        ],
        ("dim") := 15,
        ("harmonic_dim") := 9,
        ("id") := "polar-4",
        ("kind") := "polar",
        ("multiplicities") := rec( ("1E1") := 2, ("1E2") := 3, ("2E1") := 2, ("2E2") := 3, ("A") := 3, ("B") := 2 ),
        ("rank") := 4
      ),
      rec(
        ("blocks") := [
          rec(
            ("basis") := [ rec( ("0,0,1") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q",
            ("irrep") := "A",
            ("multiplicity") := 1
          ),
          rec(
            ("basis") := [ rec( ("0,1,0") := E(4), ("1,0,0") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q(zeta)",
            ("irrep") := "1E1",
            ("multiplicity") := 1
          ),
          rec(
            ("basis") := [ rec( ("0,1,0") := -1*E(4), ("1,0,0") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q(zeta)",
            ("irrep") := "2E1",
            ("multiplicity") := 1
          )
        ],
        ("dim") := 3,
        ("harmonic_dim") := 3,
        ("id") := "axial-1",
        ("kind") := "axial",
        ("multiplicities") := rec( ("1E1") := 1, ("2E1") := 1, ("A") := 1 ),
        ("rank") := 1
      ),
      rec(
        ("blocks") := [
          rec(
            ("basis") := [ rec( ("0,2,0") := 1, ("2,0,0") := 1 ), rec( ("0,0,2") := 1 ) ],
            ("dim") := 2,
            ("field") := "Q",
            ("irrep") := "A",
            ("multiplicity") := 2
          ),
          rec(
            ("basis") := [ rec( ("0,1,1") := E(4), ("1,0,1") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q(zeta)",
            ("irrep") := "1E1",
            ("multiplicity") := 1
          ),
          rec(
            ("basis") := [ rec( ("0,1,1") := -1*E(4), ("1,0,1") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q(zeta)",
            ("irrep") := "2E1",
            ("multiplicity") := 1
          ),
          rec(
            ("basis") := [ rec( ("0,2,0") := -1, ("1,1,0") := 2*E(4), ("2,0,0") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q(zeta)",
            ("irrep") := "1E2",
            ("multiplicity") := 1
          ),
          rec(
            ("basis") := [ rec( ("0,2,0") := -1, ("1,1,0") := -2*E(4), ("2,0,0") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q(zeta)",
            ("irrep") := "2E2",
            ("multiplicity") := 1
          )
        ],
        ("dim") := 6,
        ("harmonic_dim") := 5,
        ("id") := "axial-2",
        ("kind") := "axial",
        ("multiplicities") := rec( ("1E1") := 1, ("1E2") := 1, ("2E1") := 1, ("2E2") := 1, ("A") := 2 ),
        ("rank") := 2
      ),
      rec(
        ("blocks") := [
          rec(
            ("basis") := [ rec( ("0,2,1") := 1, ("2,0,1") := 1 ), rec( ("0,0,3") := 1 ) ],
            ("dim") := 2,
            ("field") := "Q",
            ("irrep") := "A",
            ("multiplicity") := 2
          ),
          rec(
            ("basis") := [ rec( ("1,2,0") := -3, ("3,0,0") := 1 ), rec( ("0,3,0") := -1, ("2,1,0") := 3 ) ],
            ("dim") := 2,
            ("field") := "Q",
            ("irrep") := "B",
            ("multiplicity") := 2
          ),
          rec(
            ("basis") := [
              rec( ("0,3,0") := E(4), ("1,2,0") := 1, ("2,1,0") := E(4), ("3,0,0") := 1 ),
              rec( ("0,1,2") := E(4), ("1,0,2") := 1 )
            ],
            ("dim") := 2,
            ("field") := "Q(zeta)",
            ("irrep") := "1E1",
            ("multiplicity") := 2
          ),
          rec(
            ("basis") := [
              rec( ("0,3,0") := -1*E(4), ("1,2,0") := 1, ("2,1,0") := -1*E(4), ("3,0,0") := 1 ),
              rec( ("0,1,2") := -1*E(4), ("1,0,2") := 1 )
            ],
            ("dim") := 2,
            ("field") := "Q(zeta)",
            ("irrep") := "2E1",
            ("multiplicity") := 2
          ),
          rec(
            ("basis") := [ rec( ("0,2,1") := -1, ("1,1,1") := 2*E(4), ("2,0,1") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q(zeta)",
            ("irrep") := "1E2",
            ("multiplicity") := 1
          ),
          rec(
            ("basis") := [ rec( ("0,2,1") := -1, ("1,1,1") := -2*E(4), ("2,0,1") := 1 ) ],
            ("dim") := 1,
            ("field") := "Q(zeta)",
            ("irrep") := "2E2",
            ("multiplicity") := 1
          )
        ],
        ("dim") := 10,
        ("harmonic_dim") := 7,
        ("id") := "axial-3",
        ("kind") := "axial",
        ("multiplicities") := rec( ("1E1") := 2, ("1E2") := 1, ("2E1") := 2, ("2E2") := 1, ("A") := 2, ("B") := 2 ),
        ("rank") := 3
      ),
      rec(
        ("blocks") := [
          rec(
            ("basis") := [
              rec( ("11") := 2, ("22") := 2, ("66") := 1 ),
              rec( ("12") := 2, ("66") := -1 ),
              rec( ("13") := 1, ("23") := 1 ),
              rec( ("33") := 1 ),
              rec( ("44") := 1, ("55") := 1 )
            ],
            ("dim") := 5,
            ("field") := "Q",
            ("irrep") := "A",
            ("multiplicity") := 5
          ),
          rec(
            ("basis") := [
              rec( ("14") := 1, ("24") := -1, ("56") := 1 ),
              rec( ("15") := 1, ("25") := -1, ("46") := -1 )
            ],
            ("dim") := 2,
            ("field") := "Q",
            ("irrep") := "B",
            ("multiplicity") := 2
          ),
          rec(
            ("basis") := [
              rec( ("14") := 2, ("25") := -2*E(4), ("46") := E(4), ("56") := -1 ),
              rec( ("15") := 2, ("24") := 2*E(4), ("46") := 1, ("56") := E(4) ),
              rec( ("34") := 1, ("35") := -1*E(4) )
            ],
            ("dim") := 3,
            ("field") := "Q(zeta)",
            ("irrep") := "1E1",
            ("multiplicity") := 3
          ),
          rec(
            ("basis") := [
              rec( ("14") := 2, ("25") := 2*E(4), ("46") := -1*E(4), ("56") := -1 ),
              rec( ("15") := 2, ("24") := -2*E(4), ("46") := 1, ("56") := -1*E(4) ),
              rec( ("34") := 1, ("35") := E(4) )
            ],
            ("dim") := 3,
            ("field") := "Q(zeta)",
            ("irrep") := "2E1",
            ("multiplicity") := 3
          ),
          rec(
            ("basis") := [
              rec( ("11") := 2, ("16") := E(4), ("22") := -2, ("26") := E(4) ),
              rec( ("12") := 2, ("16") := 3*E(4), ("22") := -4, ("26") := -1*E(4), ("66") := 2 ),
              rec( ("13") := 1, ("23") := -1, ("36") := E(4) ),
              rec( ("44") := 1, ("45") := -1*E(4), ("55") := -1 )
            ],
            ("dim") := 4,
            ("field") := "Q(zeta)",
            ("irrep") := "1E2",
            ("multiplicity") := 4
          ),
          rec(
            ("basis") := [
              rec( ("11") := 2, ("16") := -1*E(4), ("22") := -2, ("26") := -1*E(4) ),
              rec( ("12") := 2, ("16") := -3*E(4), ("22") := -4, ("26") := E(4), ("66") := 2 ),
              rec( ("13") := 1, ("23") := -1, ("36") := -1*E(4) ),
              rec( ("44") := 1, ("45") := E(4), ("55") := -1 )
            ],
            ("dim") := 4,
            ("field") := "Q(zeta)",
            ("irrep") := "2E2",
            ("multiplicity") := 4
          )
        ],
        ("dim") := 21,
        ("id") := "elastic",
        ("kind") := "polar",
        ("multiplicities") := rec( ("1E1") := 3, ("1E2") := 4, ("2E1") := 3, ("2E2") := 4, ("A") := 5, ("B") := 2 ),
        ("rank") := 4
      ),
      rec(
        ("blocks") := [
          rec(
            ("basis") := [
              rec( ("14") := 1, ("25") := -1 ),
              rec( ("15") := 1, ("24") := 1 ),
              rec( ("31") := 1, ("32") := 1 ),
              rec( ("33") := 1 )
            ],
            ("dim") := 4,
            ("field") := "Q",
            ("irrep") := "A",
            ("multiplicity") := 4
          ),
          rec(
            ("basis") := [
              rec( ("11") := 1, ("12") := -1, ("26") := -2 ),
              rec( ("16") := 2, ("21") := 1, ("22") := -1 )
            ],
            ("dim") := 2,
            ("field") := "Q",
            ("irrep") := "B",
            ("multiplicity") := 2
          ),
          rec(
            ("basis") := [
              rec( ("11") := 1, ("16") := E(4), ("22") := E(4), ("26") := 1 ),
              rec( ("12") := 1, ("16") := -1*E(4), ("21") := E(4), ("26") := -1 ),
              rec( ("13") := 1, ("23") := E(4) ),
              rec( ("34") := 1, ("35") := -1*E(4) )
            ],
            ("dim") := 4,
            ("field") := "Q(zeta)",
            ("irrep") := "1E1",
            ("multiplicity") := 4
          ),
          rec(
            ("basis") := [
              rec( ("11") := 1, ("16") := -1*E(4), ("22") := -1*E(4), ("26") := 1 ),
              rec( ("12") := 1, ("16") := E(4), ("21") := -1*E(4), ("26") := -1 ),
              rec( ("13") := 1, ("23") := -1*E(4) ),
              rec( ("34") := 1, ("35") := E(4) )
            ],
            ("dim") := 4,
            ("field") := "Q(zeta)",
            ("irrep") := "2E1",
            ("multiplicity") := 4
          ),
          rec(
            ("basis") := [
              rec( ("14") := 1, ("15") := -1*E(4), ("24") := E(4), ("25") := 1 ),
              rec( ("31") := 1, ("32") := -1, ("36") := 2*E(4) )
            ],
            ("dim") := 2,
            ("field") := "Q(zeta)",
            ("irrep") := "1E2",
            ("multiplicity") := 2
          ),
          rec(
            ("basis") := [
              rec( ("14") := 1, ("15") := E(4), ("24") := -1*E(4), ("25") := 1 ),
              rec( ("31") := 1, ("32") := -1, ("36") := -2*E(4) )
            ],
            ("dim") := 2,
            ("field") := "Q(zeta)",
            ("irrep") := "2E2",
            ("multiplicity") := 2
          )
        ],
        ("dim") := 18,
        ("id") := "piezoelectric",
        ("kind") := "polar",
        ("multiplicities") := rec( ("1E1") := 4, ("1E2") := 2, ("2E1") := 4, ("2E2") := 2, ("A") := 4, ("B") := 2 ),
        ("rank") := 3
      ),
      rec(
        ("blocks") := [
          rec(
            ("basis") := [
              rec( ("13") := 1, ("23") := 1 ),
              rec( ("33") := 1 ),
              rec( ("41") := 1, ("52") := -1 ),
              rec( ("42") := 1, ("51") := 1 )
            ],
            ("dim") := 4,
            ("field") := "Q",
            ("irrep") := "A",
            ("multiplicity") := 4
          ),
          rec(
            ("basis") := [
              rec( ("11") := 1, ("21") := -1, ("62") := -2 ),
              rec( ("12") := 1, ("22") := -1, ("61") := 2 )
            ],
            ("dim") := 2,
            ("field") := "Q",
            ("irrep") := "B",
            ("multiplicity") := 2
          ),
          rec(
            ("basis") := [
              rec( ("11") := 1, ("22") := E(4), ("61") := E(4), ("62") := 1 ),
              rec( ("12") := 1, ("21") := -1*E(4), ("61") := -1, ("62") := E(4) ),
              rec( ("31") := 1, ("32") := E(4) ),
              rec( ("43") := 1, ("53") := -1*E(4) )
            ],
            ("dim") := 4,
            ("field") := "Q(zeta)",
            ("irrep") := "1E1",
            ("multiplicity") := 4
          ),
          rec(
            ("basis") := [
              rec( ("11") := 1, ("22") := -1*E(4), ("61") := -1*E(4), ("62") := 1 ),
              rec( ("12") := 1, ("21") := E(4), ("61") := -1, ("62") := -1*E(4) ),
              rec( ("31") := 1, ("32") := -1*E(4) ),
              rec( ("43") := 1, ("53") := E(4) )
            ],
            ("dim") := 4,
            ("field") := "Q(zeta)",
            ("irrep") := "2E1",
            ("multiplicity") := 4
          ),
          rec(
            ("basis") := [
              rec( ("13") := 1, ("23") := -1, ("63") := 2*E(4) ),
              rec( ("41") := 1, ("42") := E(4), ("51") := -1*E(4), ("52") := 1 )
            ],
            ("dim") := 2,
            ("field") := "Q(zeta)",
            ("irrep") := "1E2",
            ("multiplicity") := 2
          ),
          rec(
            ("basis") := [
              rec( ("13") := 1, ("23") := -1, ("63") := -2*E(4) ),
              rec( ("41") := 1, ("42") := -1*E(4), ("51") := E(4), ("52") := 1 )
            ],
            ("dim") := 2,
            ("field") := "Q(zeta)",
            ("irrep") := "2E2",
            ("multiplicity") := 2
          )
        ],
        ("dim") := 18,
        ("id") := "electrogyration",
        ("kind") := "axial",
        ("multiplicities") := rec( ("1E1") := 4, ("1E2") := 2, ("2E1") := 4, ("2E2") := 2, ("A") := 4, ("B") := 2 ),
        ("rank") := 3
      ),
      rec(
        ("blocks") := [
          rec(
            ("basis") := [
              rec( ("11") := 2, ("22") := 2, ("66") := 1 ),
              rec( ("12") := 2, ("21") := 2, ("66") := -1 ),
              rec( ("13") := 1, ("23") := 1 ),
              rec( ("16") := 1, ("26") := -1, ("61") := -1, ("62") := 1 ),
              rec( ("31") := 1, ("32") := 1 ),
              rec( ("33") := 1 ),
              rec( ("44") := 1, ("55") := 1 ),
              rec( ("45") := 1, ("54") := -1 )
            ],
            ("dim") := 8,
            ("field") := "Q",
            ("irrep") := "A",
            ("multiplicity") := 8
          ),
          rec(
            ("basis") := [
              rec( ("14") := 1, ("24") := -1, ("65") := 1 ),
              rec( ("15") := 1, ("25") := -1, ("64") := -1 ),
              rec( ("41") := 1, ("42") := -1, ("56") := 1 ),
              rec( ("46") := 1, ("51") := -1, ("52") := 1 )
            ],
            ("dim") := 4,
            ("field") := "Q",
            ("irrep") := "B",
            ("multiplicity") := 4
          ),
          rec(
            ("basis") := [
              rec( ("14") := 2, ("25") := -2*E(4), ("64") := E(4), ("65") := -1 ),
              rec( ("15") := 2, ("24") := 2*E(4), ("64") := 1, ("65") := E(4) ),
              rec( ("34") := 1, ("35") := -1*E(4) ),
              rec( ("41") := 2, ("46") := E(4), ("52") := -2*E(4), ("56") := -1 ),
              rec( ("42") := 2, ("46") := -1*E(4), ("51") := -2*E(4), ("56") := 1 ),
              rec( ("43") := 1, ("53") := -1*E(4) )
            ],
            ("dim") := 6,
            ("field") := "Q(zeta)",
            ("irrep") := "1E1",
            ("multiplicity") := 6
          ),
          rec(
            ("basis") := [
              rec( ("14") := 2, ("25") := 2*E(4), ("64") := -1*E(4), ("65") := -1 ),
              rec( ("15") := 2, ("24") := -2*E(4), ("64") := 1, ("65") := -1*E(4) ),
              rec( ("34") := 1, ("35") := E(4) ),
              rec( ("41") := 2, ("46") := -1*E(4), ("52") := 2*E(4), ("56") := -1 ),
              rec( ("42") := 2, ("46") := E(4), ("51") := 2*E(4), ("56") := 1 ),
              rec( ("43") := 1, ("53") := E(4) )
            ],
            ("dim") := 6,
            ("field") := "Q(zeta)",
            ("irrep") := "2E1",
            ("multiplicity") := 6
          ),
          rec(
            ("basis") := [
              rec(
                ("11") := 4,
                ("21") := -2,
                ("22") := -2,
                ("26") := 2*E(4),
                ("61") := E(4),
                ("62") := 3*E(4),
                ("66") := -1
              ),
              rec(
                ("12") := 4,
                ("21") := -2,
                ("22") := -2,
                ("26") := -2*E(4),
                ("61") := 3*E(4),
                ("62") := E(4),
                ("66") := 1
              ),
              rec( ("13") := 1, ("23") := -1, ("63") := E(4) ),
              rec(
                ("16") := 2,
                ("21") := -2*E(4),
                ("22") := 2*E(4),
                ("61") := 1,
                ("62") := -1,
                ("66") := -1*E(4)
              ),
              rec( ("31") := 1, ("32") := -1, ("36") := E(4) ),
              rec( ("44") := 1, ("45") := -1*E(4), ("54") := -1*E(4), ("55") := -1 )
            ],
            ("dim") := 6,
            ("field") := "Q(zeta)",
            ("irrep") := "1E2",
            ("multiplicity") := 6
          ),
          rec(
            ("basis") := [
              rec(
                ("11") := 4,
                ("21") := -2,
                ("22") := -2,
                ("26") := -2*E(4),
                ("61") := -1*E(4),
                ("62") := -3*E(4),
                ("66") := -1
              ),
              rec(
                ("12") := 4,
                ("21") := -2,
                ("22") := -2,
                ("26") := 2*E(4),
                ("61") := -3*E(4),
                ("62") := -1*E(4),
                ("66") := 1
              ),
              rec( ("13") := 1, ("23") := -1, ("63") := -1*E(4) ),
              rec(
                ("16") := 2,
                ("21") := 2*E(4),
                ("22") := -2*E(4),
                ("61") := 1,
                ("62") := -1,
                ("66") := E(4)
              ),
              rec( ("31") := 1, ("32") := -1, ("36") := -1*E(4) ),
              rec( ("44") := 1, ("45") := E(4), ("54") := E(4), ("55") := -1 )
            ],
            ("dim") := 6,
            ("field") := "Q(zeta)",
            ("irrep") := "2E2",
            ("multiplicity") := 6
          )
        ],
        ("dim") := 36,
        ("id") := "photoelastic",
        ("kind") := "polar",
        ("multiplicities") := rec( ("1E1") := 6, ("1E2") := 6, ("2E1") := 6, ("2E2") := 6, ("A") := 8, ("B") := 4 ),
        ("rank") := 4
      ),
      rec(
        ("blocks") := [
          rec(
            ("basis") := [
              rec( ("1111") := 3, ("1122") := 1, ("2112") := 1, ("2222") := 3 ),
              rec( ("1112") := 1, ("1222") := 3, ("2111") := -3, ("2122") := -1 ),
              rec( ("1133") := 1, ("2233") := 1 ),
              rec( ("1233") := 1, ("2133") := -1 ),
              rec( ("3113") := 1, ("3223") := 1 ),
              rec( ("3333") := 1 )
            ],
            ("dim") := 6,
            ("field") := "Q",
            ("irrep") := "A",
            ("multiplicity") := 6
          ),
          rec(
            ("basis") := [
              rec( ("1113") := 1, ("1223") := -1, ("2123") := -1 ),
              rec( ("1123") := 1, ("2113") := 1, ("2223") := -1 ),
              rec( ("3111") := 1, ("3122") := -1 ),
              rec( ("3112") := 1, ("3222") := -1 )
            ],
            ("dim") := 4,
            ("field") := "Q",
            ("irrep") := "B",
            ("multiplicity") := 4
          ),
          rec(
            ("basis") := [
              rec( ("1113") := 1, ("1223") := 1, ("2113") := E(4), ("2223") := E(4) ),
              rec( ("1123") := 1, ("1223") := 2*E(4), ("2113") := -2, ("2123") := -1*E(4) ),
              rec( ("1333") := 1, ("2333") := E(4) ),
              rec( ("3111") := 3, ("3112") := E(4), ("3122") := 1, ("3222") := 3*E(4) ),
              rec( ("3133") := 1, ("3233") := E(4) )
            ],
            ("dim") := 5,
            ("field") := "Q(zeta)",
            ("irrep") := "1E1",
            ("multiplicity") := 5
          ),
          rec(
            ("basis") := [
              rec( ("1113") := 1, ("1223") := 1, ("2113") := -1*E(4), ("2223") := -1*E(4) ),
              rec( ("1123") := 1, ("1223") := -2*E(4), ("2113") := -2, ("2123") := E(4) ),
              rec( ("1333") := 1, ("2333") := -1*E(4) ),
              rec( ("3111") := 3, ("3112") := -1*E(4), ("3122") := 1, ("3222") := -3*E(4) ),
              rec( ("3133") := 1, ("3233") := -1*E(4) )
            ],
            ("dim") := 5,
            ("field") := "Q(zeta)",
            ("irrep") := "2E1",
            ("multiplicity") := 5
          ),
          rec(
            ("basis") := [
              rec(
                ("1111") := 2,
                ("1222") := 2*E(4),
                ("2111") := E(4),
                ("2112") := -1,
                ("2122") := E(4),
                ("2222") := -1
              ),
              rec( ("1112") := 1, ("1222") := -1, ("2112") := -1*E(4), ("2222") := E(4) ),
              rec(
                ("1122") := 2,
                ("1222") := 2*E(4),
                ("2111") := 3*E(4),
                ("2112") := -1,
                ("2122") := -1*E(4),
                ("2222") := -1
              ),
              rec( ("1133") := 1, ("1233") := E(4), ("2133") := E(4), ("2233") := -1 ),
              rec( ("3113") := 1, ("3123") := E(4), ("3223") := -1 )
            ],
            ("dim") := 5,
            ("field") := "Q(zeta)",
            ("irrep") := "1E2",
            ("multiplicity") := 5
          ),
          rec(
            ("basis") := [
              rec(
                ("1111") := 2,
                ("1222") := -2*E(4),
                ("2111") := -1*E(4),
                ("2112") := -1,
                ("2122") := -1*E(4),
                ("2222") := -1
              ),
              rec( ("1112") := 1, ("1222") := -1, ("2112") := E(4), ("2222") := -1*E(4) ),
              rec(
                ("1122") := 2,
                ("1222") := -2*E(4),
                ("2111") := -3*E(4),
                ("2112") := -1,
                ("2122") := E(4),
                ("2222") := -1
              ),
              rec( ("1133") := 1, ("1233") := -1*E(4), ("2133") := -1*E(4), ("2233") := -1 ),
              rec( ("3113") := 1, ("3123") := -1*E(4), ("3223") := -1 )
            ],
            ("dim") := 5,
            ("field") := "Q(zeta)",
            ("irrep") := "2E2",
            ("multiplicity") := 5
          )
        ],
        ("dim") := 30,
        ("id") := "third-harmonic",
        ("kind") := "polar",
        ("multiplicities") := rec( ("1E1") := 5, ("1E2") := 5, ("2E1") := 5, ("2E2") := 5, ("A") := 6, ("B") := 4 ),
        ("rank") := 4
      ),
      rec(
        ("dim") := 81,
        ("id") := "general-4",
        ("kind") := "polar",
        ("multiplicities") := rec( ("1E1") := 16, ("1E2") := 11, ("2E1") := 16, ("2E2") := 11, ("A") := 19, ("B") := 8 ),
        ("rank") := 4
      )
    ]
  ),
  ("character_table") := rec(
    ("class_count") := 6,
    ("classes") := [
      rec(
        ("ambivalent") := true,
        ("angle") := [ 0, 1 ],
        ("axis_order_n") := 1,
        ("axis_type") := "identity",
        ("centralizer_order") := 6,
        ("det") := 1,
        ("display") := "E",
        ("element_order") := 1,
        ("id") := "E",
        ("inverse_class") := "E",
        ("label") := "E",
        ("pole") := rec( ("kind") := "none" ),
        ("power_map") := "E",
        ("power_maps") := rec( ("2") := "E", ("3") := "E" ),
        ("size") := 1
      ),
      rec(
        ("ambivalent") := false,
        ("angle") := [ 1, 6 ],
        ("axis_order_n") := 6,
        ("axis_type") := "principal",
        ("centralizer_order") := 6,
        ("det") := 1,
        ("display") := "C_{6}",
        ("element_order") := 6,
        ("id") := "C6",
        ("inverse_class") := "C65",
        ("label") := "C_6",
        ("pole") := rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
        ("power_map") := "C3",
        ("power_maps") := rec( ("2") := "C3", ("3") := "C2" ),
        ("size") := 1
      ),
      rec(
        ("ambivalent") := false,
        ("angle") := [ 1, 3 ],
        ("axis_order_n") := 3,
        ("axis_type") := "principal",
        ("centralizer_order") := 6,
        ("det") := 1,
        ("display") := "C_{3}",
        ("element_order") := 3,
        ("id") := "C3",
        ("inverse_class") := "C32",
        ("label") := "C_3",
        ("pole") := rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
        ("power_map") := "C32",
        ("power_maps") := rec( ("2") := "C32", ("3") := "E" ),
        ("size") := 1
      ),
      rec(
        ("ambivalent") := true,
        ("angle") := [ 1, 2 ],
        ("axis_order_n") := 2,
        ("axis_type") := "principal",
        ("centralizer_order") := 6,
        ("det") := 1,
        ("display") := "C_{2}",
        ("element_order") := 2,
        ("id") := "C2",
        ("inverse_class") := "C2",
        ("label") := "C_2",
        ("pole") := rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
        ("power_map") := "E",
        ("power_maps") := rec( ("2") := "E", ("3") := "C2" ),
        ("size") := 1
      ),
      rec(
        ("ambivalent") := false,
        ("angle") := [ 2, 3 ],
        ("axis_order_n") := 3,
        ("axis_type") := "principal",
        ("centralizer_order") := 6,
        ("det") := 1,
        ("display") := "C_{3}^{2}",
        ("element_order") := 3,
        ("id") := "C32",
        ("inverse_class") := "C3",
        ("label") := "C_3^2",
        ("pole") := rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
        ("power_map") := "C3",
        ("power_maps") := rec( ("2") := "C3", ("3") := "E" ),
        ("size") := 1
      ),
      rec(
        ("ambivalent") := false,
        ("angle") := [ 5, 6 ],
        ("axis_order_n") := 6,
        ("axis_type") := "principal",
        ("centralizer_order") := 6,
        ("det") := 1,
        ("display") := "C_{6}^{5}",
        ("element_order") := 6,
        ("id") := "C65",
        ("inverse_class") := "C6",
        ("label") := "C_6^5",
        ("pole") := rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
        ("power_map") := "C32",
        ("power_maps") := rec( ("2") := "C32", ("3") := "C2" ),
        ("size") := 1
      )
    ],
    ("irreps") := [
      rec(
        ("bethe") := "Gamma_1",
        ("bilbao") := "Gamma_1",
        ("chi") := [ 1, 1, 1, 1, 1, 1 ],
        ("conjugate_of") := fail,
        ("dim") := 1,
        ("display") := "A",
        ("frobenius_schur") := 1,
        ("id") := "A",
        ("image") := "C_1",
        ("kernel") := "n03",
        ("label") := "A",
        ("matrices") := rec(
          ("by_element") := [ [ [ 1 ] ], [ [ 1 ] ], [ [ 1 ] ], [ [ 1 ] ], [ [ 1 ] ], [ [ 1 ] ] ],
          ("construction") := rec( ("method") := "linear", ("note") := "D(g) = [chi(g)]" ),
          ("dim") := 1,
          ("unitary") := true
        ),
        ("mulliken") := "A",
        ("pair_label") := fail
      ),
      rec(
        ("bethe") := "Gamma_4",
        ("bilbao") := "Gamma_2",
        ("chi") := [ 1, -1, 1, -1, 1, -1 ],
        ("conjugate_of") := fail,
        ("dim") := 1,
        ("display") := "B",
        ("frobenius_schur") := 1,
        ("id") := "B",
        ("image") := "C_2",
        ("kernel") := "n02",
        ("label") := "B",
        ("matrices") := rec(
          ("by_element") := [ [ [ 1 ] ], [ [ -1 ] ], [ [ 1 ] ], [ [ -1 ] ], [ [ 1 ] ], [ [ -1 ] ] ],
          ("construction") := rec( ("method") := "linear", ("note") := "D(g) = [chi(g)]" ),
          ("dim") := 1,
          ("unitary") := true
        ),
        ("mulliken") := "B",
        ("pair_label") := fail
      ),
      rec(
        ("bethe") := "Gamma_5",
        ("bilbao") := "Gamma_4",
        ("chi") := [ 1, 1+E(3), E(3), -1, -1+-1*E(3), -1*E(3) ],
        ("conjugate_of") := "2E1",
        ("dim") := 1,
        ("display") := "{}^{1}E_{1}",
        ("frobenius_schur") := 0,
        ("id") := "1E1",
        ("image") := "C_6",
        ("kernel") := "n00",
        ("label") := "1E_1",
        ("matrices") := rec(
          ("by_element") := [
            [ [ 1 ] ],
            [ [ 1+E(3) ] ],
            [ [ E(3) ] ],
            [ [ -1 ] ],
            [ [ -1+-1*E(3) ] ],
            [ [ -1*E(3) ] ]
          ],
          ("construction") := rec( ("method") := "linear", ("note") := "D(g) = [chi(g)]" ),
          ("dim") := 1,
          ("unitary") := true
        ),
        ("mulliken") := "1E_1",
        ("pair_label") := "E_1"
      ),
      rec(
        ("bethe") := "Gamma_6",
        ("bilbao") := "Gamma_6",
        ("chi") := [ 1, -1*E(3), -1+-1*E(3), -1, E(3), 1+E(3) ],
        ("conjugate_of") := "1E1",
        ("dim") := 1,
        ("display") := "{}^{2}E_{1}",
        ("frobenius_schur") := 0,
        ("id") := "2E1",
        ("image") := "C_6",
        ("kernel") := "n00",
        ("label") := "2E_1",
        ("matrices") := rec(
          ("by_element") := [
            [ [ 1 ] ],
            [ [ -1*E(3) ] ],
            [ [ -1+-1*E(3) ] ],
            [ [ -1 ] ],
            [ [ E(3) ] ],
            [ [ 1+E(3) ] ]
          ],
          ("construction") := rec( ("method") := "linear", ("note") := "D(g) = [chi(g)]" ),
          ("dim") := 1,
          ("unitary") := true
        ),
        ("mulliken") := "2E_1",
        ("pair_label") := "E_1"
      ),
      rec(
        ("bethe") := "Gamma_3",
        ("bilbao") := "Gamma_5",
        ("chi") := [ 1, E(3), -1+-1*E(3), 1, E(3), -1+-1*E(3) ],
        ("conjugate_of") := "2E2",
        ("dim") := 1,
        ("display") := "{}^{1}E_{2}",
        ("frobenius_schur") := 0,
        ("id") := "1E2",
        ("image") := "C_3",
        ("kernel") := "n01",
        ("label") := "1E_2",
        ("matrices") := rec(
          ("by_element") := [
            [ [ 1 ] ],
            [ [ E(3) ] ],
            [ [ -1+-1*E(3) ] ],
            [ [ 1 ] ],
            [ [ E(3) ] ],
            [ [ -1+-1*E(3) ] ]
          ],
          ("construction") := rec( ("method") := "linear", ("note") := "D(g) = [chi(g)]" ),
          ("dim") := 1,
          ("unitary") := true
        ),
        ("mulliken") := "1E_2",
        ("pair_label") := "E_2"
      ),
      rec(
        ("bethe") := "Gamma_2",
        ("bilbao") := "Gamma_3",
        ("chi") := [ 1, -1+-1*E(3), E(3), 1, -1+-1*E(3), E(3) ],
        ("conjugate_of") := "1E2",
        ("dim") := 1,
        ("display") := "{}^{2}E_{2}",
        ("frobenius_schur") := 0,
        ("id") := "2E2",
        ("image") := "C_3",
        ("kernel") := "n01",
        ("label") := "2E_2",
        ("matrices") := rec(
          ("by_element") := [
            [ [ 1 ] ],
            [ [ -1+-1*E(3) ] ],
            [ [ E(3) ] ],
            [ [ 1 ] ],
            [ [ -1+-1*E(3) ] ],
            [ [ E(3) ] ]
          ],
          ("construction") := rec( ("method") := "linear", ("note") := "D(g) = [chi(g)]" ),
          ("dim") := 1,
          ("unitary") := true
        ),
        ("mulliken") := "2E_2",
        ("pair_label") := "E_2"
      )
    ]
  ),
  ("clebsch_gordan") := rec(
    ("irreps") := [ "A", "B", "1E1", "2E1", "1E2", "2E2" ],
    ("kind") := "table",
    ("products") := [
      rec(
        ("a") := "A",
        ("b") := "A",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "A",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "B",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "B",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E1",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "2E1",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E1",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E2",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "A",
        ("b") := "2E2",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E2",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B",
        ("b") := "B",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "A",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E1",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E2",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B",
        ("b") := "2E1",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E2",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E1",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "B",
        ("b") := "2E2",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E1",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "2E1",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "A",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E2",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "B",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "2E2",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E1",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "2E1",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E2",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "1E2",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E1",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "2E2",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "B",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "1E2",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "2E2",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "2E2",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "A",
            ("kappa") := 1,
            ("partners") := [
              rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1, ("k") := 1 ) ] )
            ],
            ("separation") := "unique"
          )
        ]
      ),
      rec(
        ("a") := "2E2",
        ("b") := "2E2",
        ("couplings") := [
          rec(
            ("N") := 1,
            ("c") := "1E2",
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
    ("count") := 6,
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
        ("angle") := [ 1, 6 ],
        ("class_id") := "C6",
        ("class_label") := "C_6",
        ("det") := 1,
        ("euler") := rec(
          ("alpha") := rec( ("turn") := [ 0, 1 ] ),
          ("beta") := rec( ("turn") := [ 0, 1 ] ),
          ("gamma") := rec( ("turn") := [ 1, 6 ] )
        ),
        ("index") := 1,
        ("inverse") := 5,
        ("matrix") := [ [ 1/2, E(12)+-1/2*E(12)^3, 0 ], [ -1*E(12)+1/2*E(12)^3, 1/2, 0 ], [ 0, 0, 1 ] ],
        ("operation") := rec(
          ("axis_count") := 1,
          ("axis_index") := 1,
          ("name") := "C_6^+",
          ("root") := "C_6",
          ("sense") := "+"
        ),
        ("order") := 6,
        ("pole") := rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
        ("symbol") := "C_6"
      ),
      rec(
        ("angle") := [ 1, 3 ],
        ("class_id") := "C3",
        ("class_label") := "C_3",
        ("det") := 1,
        ("euler") := rec(
          ("alpha") := rec( ("turn") := [ 0, 1 ] ),
          ("beta") := rec( ("turn") := [ 0, 1 ] ),
          ("gamma") := rec( ("turn") := [ 1, 3 ] )
        ),
        ("index") := 2,
        ("inverse") := 4,
        ("matrix") := [ [ -1/2, E(12)+-1/2*E(12)^3, 0 ], [ -1*E(12)+1/2*E(12)^3, -1/2, 0 ], [ 0, 0, 1 ] ],
        ("operation") := rec(
          ("axis_count") := 1,
          ("axis_index") := 1,
          ("name") := "C_3^+",
          ("root") := "C_3",
          ("sense") := "+"
        ),
        ("order") := 3,
        ("pole") := rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
        ("symbol") := "C_3"
      ),
      rec(
        ("angle") := [ 1, 2 ],
        ("class_id") := "C2",
        ("class_label") := "C_2",
        ("det") := 1,
        ("euler") := rec(
          ("alpha") := rec( ("turn") := [ 0, 1 ] ),
          ("beta") := rec( ("turn") := [ 0, 1 ] ),
          ("gamma") := rec( ("turn") := [ 1, 2 ] )
        ),
        ("index") := 3,
        ("inverse") := 3,
        ("matrix") := [ [ -1, 0, 0 ], [ 0, -1, 0 ], [ 0, 0, 1 ] ],
        ("operation") := rec(
          ("axis_count") := 1,
          ("axis_index") := 1,
          ("name") := "C_2",
          ("root") := "C_2",
          ("sense") := fail
        ),
        ("order") := 2,
        ("pole") := rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
        ("symbol") := "C_2"
      ),
      rec(
        ("angle") := [ 2, 3 ],
        ("class_id") := "C32",
        ("class_label") := "C_3^2",
        ("det") := 1,
        ("euler") := rec(
          ("alpha") := rec( ("turn") := [ 0, 1 ] ),
          ("beta") := rec( ("turn") := [ 0, 1 ] ),
          ("gamma") := rec( ("turn") := [ -1, 3 ] )
        ),
        ("index") := 4,
        ("inverse") := 2,
        ("matrix") := [ [ -1/2, -1*E(12)+1/2*E(12)^3, 0 ], [ E(12)+-1/2*E(12)^3, -1/2, 0 ], [ 0, 0, 1 ] ],
        ("operation") := rec(
          ("axis_count") := 1,
          ("axis_index") := 1,
          ("name") := "C_3^2-",
          ("root") := "C_3^2",
          ("sense") := "-"
        ),
        ("order") := 3,
        ("pole") := rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
        ("symbol") := "C_3^2"
      ),
      rec(
        ("angle") := [ 5, 6 ],
        ("class_id") := "C65",
        ("class_label") := "C_6^5",
        ("det") := 1,
        ("euler") := rec(
          ("alpha") := rec( ("turn") := [ 0, 1 ] ),
          ("beta") := rec( ("turn") := [ 0, 1 ] ),
          ("gamma") := rec( ("turn") := [ -1, 6 ] )
        ),
        ("index") := 5,
        ("inverse") := 1,
        ("matrix") := [ [ 1/2, -1*E(12)+1/2*E(12)^3, 0 ], [ E(12)+-1/2*E(12)^3, 1/2, 0 ], [ 0, 0, 1 ] ],
        ("operation") := rec(
          ("axis_count") := 1,
          ("axis_index") := 1,
          ("name") := "C_6^5-",
          ("root") := "C_6^5",
          ("sense") := "-"
        ),
        ("order") := 6,
        ("pole") := rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
        ("symbol") := "C_6^5"
      )
    ],
    ("multiplication_table") := [
      [ 0, 1, 2, 3, 4, 5 ],
      [ 1, 2, 3, 4, 5, 0 ],
      [ 2, 3, 4, 5, 0, 1 ],
      [ 3, 4, 5, 0, 1, 2 ],
      [ 4, 5, 0, 1, 2, 3 ],
      [ 5, 0, 1, 2, 3, 4 ]
    ]
  ),
  ("fundamental_domain") := rec(
    ("cell") := rec(
      ("facets") := [
        rec(
          ("angle") := [ 1, 6 ],
          ("distance") := 2+-2*E(12)+E(12)^3,
          ("element") := 1,
          ("inverse") := 5,
          ("unit_axis") := [ 0, 0, 1 ]
        )
      ],
      ("shape") := "slab",
      ("vertices") := []
    ),
    ("components") := [ "proper", "improper" ],
    ("harmonics") := rec(
      ("blocks") := "rotation/C6#/subduction_basis",
      ("count") := [
        rec( ("J") := 0, ("harmonics") := 1, ("invariants") := 1, ("p") := 1 ),
        rec( ("J") := 0, ("harmonics") := 1, ("invariants") := 1, ("p") := -1 ),
        rec( ("J") := 1, ("harmonics") := 3, ("invariants") := 1, ("p") := 1 ),
        rec( ("J") := 1, ("harmonics") := 3, ("invariants") := 1, ("p") := -1 ),
        rec( ("J") := 2, ("harmonics") := 5, ("invariants") := 1, ("p") := 1 ),
        rec( ("J") := 2, ("harmonics") := 5, ("invariants") := 1, ("p") := -1 ),
        rec( ("J") := 3, ("harmonics") := 7, ("invariants") := 1, ("p") := 1 ),
        rec( ("J") := 3, ("harmonics") := 7, ("invariants") := 1, ("p") := -1 ),
        rec( ("J") := 4, ("harmonics") := 9, ("invariants") := 1, ("p") := 1 ),
        rec( ("J") := 4, ("harmonics") := 9, ("invariants") := 1, ("p") := -1 ),
        rec( ("J") := 5, ("harmonics") := 11, ("invariants") := 1, ("p") := 1 ),
        rec( ("J") := 5, ("harmonics") := 11, ("invariants") := 1, ("p") := -1 ),
        rec( ("J") := 6, ("harmonics") := 39, ("invariants") := 3, ("p") := 1 ),
        rec( ("J") := 6, ("harmonics") := 39, ("invariants") := 3, ("p") := -1 ),
        rec( ("J") := 7, ("harmonics") := 45, ("invariants") := 3, ("p") := 1 ),
        rec( ("J") := 7, ("harmonics") := 45, ("invariants") := 3, ("p") := -1 ),
        rec( ("J") := 8, ("harmonics") := 51, ("invariants") := 3, ("p") := 1 ),
        rec( ("J") := 8, ("harmonics") := 51, ("invariants") := 3, ("p") := -1 ),
        rec( ("J") := 9, ("harmonics") := 57, ("invariants") := 3, ("p") := 1 ),
        rec( ("J") := 9, ("harmonics") := 57, ("invariants") := 3, ("p") := -1 ),
        rec( ("J") := 10, ("harmonics") := 63, ("invariants") := 3, ("p") := 1 ),
        rec( ("J") := 10, ("harmonics") := 63, ("invariants") := 3, ("p") := -1 )
      ],
      ("determinant") := "A",
      ("euler") := "rotation/SO3#/character_functions/irrep_families/0/matrices/general_element/euler",
      ("generating_function") := rec(
        ("denominator") := [ 1, 1, 6, 6 ],
        ("numerators") := [
          rec(
            ("coefficients") := [ 1, 1, 0, 0, 0, 0, 24, -24, 0, 0, 0, 0, -1, -1 ],
            ("irrep_id") := "A",
            ("parity") := "(-1)^J"
          ),
          rec(
            ("coefficients") := [ 1, 1, 0, 0, 0, 0, 24, -24, 0, 0, 0, 0, -1, -1 ],
            ("irrep_id") := "A",
            ("parity") := "-(-1)^J"
          )
        ]
      ),
      ("norm") := rec(
        ("divisor") := rec( ("coefficient") := 2, ("constant") := 1, ("index_symbol") := "J" ),
        ("rule") := "the integral of |f_(kappa,m)|^2 over the domain is vol(domain)/(2J+1)",
        ("volume") := "rotation/C6#/fundamental_domain/volumes/domain"
      ),
      ("rule") := "f_(kappa,m)(Q) = sum_(m') conj(c_(m')) D^(J,p)(Q)_(m'm), m = J, ..., -J, for the vector c = (c_J, ..., c_-J) of the copy kappa at J of the trivial irrep (p = (-1)^J) or of the determinant character (p = -(-1)^J), the amplitudes of its kets, and D^(J,p) the matrices of O(3) of the relation `euler`; then f_(kappa,m)(g Q) = f_(kappa,m)(Q) for every g of G: a function on the cosets G Q",
      ("trivial") := "A"
    ),
    ("space") := rec( ("lens") := [ 12, 1 ], ("name") := "lens space" ),
    ("volumes") := rec(
      ("cell") := rec( ("coefficient") := [ 4, 3 ], ("dimension") := 3, ("pi_power") := 2 ),
      ("domain") := rec( ("coefficient") := [ 8, 3 ], ("dimension") := 3, ("pi_power") := 2 ),
      ("group") := rec( ("coefficient") := [ 6, 1 ], ("dimension") := 0, ("pi_power") := 0 ),
      ("o3") := rec( ("coefficient") := [ 16, 1 ], ("dimension") := 3, ("pi_power") := 2 )
    )
  ),
  ("fusion") := rec(
    ("identity") := "A",
    ("irreps") := [ "A", "B", "1E1", "2E1", "1E2", "2E2" ],
    ("kind") := "table",
    ("n_irreps") := 6,
    ("products") := [
      rec(
        ("a") := "A",
        ("antisymmetric") := [],
        ("b") := "A",
        ("diagonal") := true,
        ("display") := "A",
        ("symmetric") := [ rec( ("irrep") := "A", ("mult") := 1 ) ],
        ("terms") := [ rec( ("irrep") := "A", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "B",
        ("diagonal") := false,
        ("display") := "B",
        ("terms") := [ rec( ("irrep") := "B", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E1",
        ("diagonal") := false,
        ("display") := "1E_1",
        ("terms") := [ rec( ("irrep") := "1E1", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "2E1",
        ("diagonal") := false,
        ("display") := "2E_1",
        ("terms") := [ rec( ("irrep") := "2E1", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "1E2",
        ("diagonal") := false,
        ("display") := "1E_2",
        ("terms") := [ rec( ("irrep") := "1E2", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "A",
        ("b") := "2E2",
        ("diagonal") := false,
        ("display") := "2E_2",
        ("terms") := [ rec( ("irrep") := "2E2", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "B",
        ("antisymmetric") := [],
        ("b") := "B",
        ("diagonal") := true,
        ("display") := "A",
        ("symmetric") := [ rec( ("irrep") := "A", ("mult") := 1 ) ],
        ("terms") := [ rec( ("irrep") := "A", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E1",
        ("diagonal") := false,
        ("display") := "2E_2",
        ("terms") := [ rec( ("irrep") := "2E2", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "2E1",
        ("diagonal") := false,
        ("display") := "1E_2",
        ("terms") := [ rec( ("irrep") := "1E2", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "1E2",
        ("diagonal") := false,
        ("display") := "2E_1",
        ("terms") := [ rec( ("irrep") := "2E1", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "B",
        ("b") := "2E2",
        ("diagonal") := false,
        ("display") := "1E_1",
        ("terms") := [ rec( ("irrep") := "1E1", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1",
        ("antisymmetric") := [],
        ("b") := "1E1",
        ("diagonal") := true,
        ("display") := "1E_2",
        ("symmetric") := [ rec( ("irrep") := "1E2", ("mult") := 1 ) ],
        ("terms") := [ rec( ("irrep") := "1E2", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "2E1",
        ("diagonal") := false,
        ("display") := "A",
        ("terms") := [ rec( ("irrep") := "A", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "1E2",
        ("diagonal") := false,
        ("display") := "B",
        ("terms") := [ rec( ("irrep") := "B", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E1",
        ("b") := "2E2",
        ("diagonal") := false,
        ("display") := "2E_1",
        ("terms") := [ rec( ("irrep") := "2E1", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1",
        ("antisymmetric") := [],
        ("b") := "2E1",
        ("diagonal") := true,
        ("display") := "2E_2",
        ("symmetric") := [ rec( ("irrep") := "2E2", ("mult") := 1 ) ],
        ("terms") := [ rec( ("irrep") := "2E2", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "1E2",
        ("diagonal") := false,
        ("display") := "1E_1",
        ("terms") := [ rec( ("irrep") := "1E1", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E1",
        ("b") := "2E2",
        ("diagonal") := false,
        ("display") := "B",
        ("terms") := [ rec( ("irrep") := "B", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2",
        ("antisymmetric") := [],
        ("b") := "1E2",
        ("diagonal") := true,
        ("display") := "2E_2",
        ("symmetric") := [ rec( ("irrep") := "2E2", ("mult") := 1 ) ],
        ("terms") := [ rec( ("irrep") := "2E2", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "1E2",
        ("b") := "2E2",
        ("diagonal") := false,
        ("display") := "A",
        ("terms") := [ rec( ("irrep") := "A", ("mult") := 1 ) ]
      ),
      rec(
        ("a") := "2E2",
        ("antisymmetric") := [],
        ("b") := "2E2",
        ("diagonal") := true,
        ("display") := "1E_2",
        ("symmetric") := [ rec( ("irrep") := "1E2", ("mult") := 1 ) ],
        ("terms") := [ rec( ("irrep") := "1E2", ("mult") := 1 ) ]
      )
    ]
  ),
  ("group") := rec(
    ("abstract_type") := "Z_6",
    ("allowed_properties") := [
      rec(
        ("jahn") := "V",
        ("properties") := [ "pyroelectricity", "the electrocaloric effect" ],
        ("spaces") := [ "polar-1" ]
      ),
      rec(
        ("jahn") := "eV",
        ("properties") := [
          "ferroaxial order",
          "the antisymmetric parts of the Seebeck and Peltier tensors"
        ],
        ("spaces") := [ "axial-1" ]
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
    ("alternative_names") := [],
    ("altmann_T") := 6,
    ("automorphisms") := rec(
      ("class_orbits") := [ [ "E" ], [ "C6", "C65" ], [ "C3", "C32" ], [ "C2" ] ],
      ("induced_class_orbits") := [ [ "E" ], [ "C6", "C65" ], [ "C3", "C32" ], [ "C2" ] ],
      ("induced_irrep_orbits") := [ [ "A" ], [ "B" ], [ "1E1", "2E1" ], [ "1E2", "2E2" ] ],
      ("induced_order") := 2,
      ("inner_order") := 1,
      ("irrep_orbits") := [ [ "A" ], [ "B" ], [ "1E1", "2E1" ], [ "1E2", "2E2" ] ],
      ("order") := 2,
      ("outer_order") := 2
    ),
    ("center") := rec(
      ("index") := 1,
      ("node") := "n03",
      ("o3_class") := "C6",
      ("order") := 6,
      ("schoenflies") := "C_6"
    ),
    ("centralizer") := rec( ("normalizer_index") := 2, ("schoenflies") := "C_infh" ),
    ("commutator_subgroup") := rec(
      ("index") := 6,
      ("node") := "n00",
      ("o3_class") := "C1",
      ("order") := 1,
      ("schoenflies") := "C_1"
    ),
    ("contains_inversion") := false,
    ("contains_sigma_h") := false,
    ("conway_smith") := "+C_6",
    ("crystal_family") := "hexagonal",
    ("crystal_system") := "hexagonal",
    ("crystallographic") := true,
    ("determinant_character") := "A",
    ("family") := rec( ("N") := 6, ("name") := "Cn" ),
    ("gap_smallgroup_id") := [ 6, 2 ],
    ("hermann_mauguin") := "6",
    ("hk") := rec( ("reason") := "not-defined-for-family", ("value") := fail ),
    ("ihrig_golubitsky") := "Z_6",
    ("lattices") := [ rec( ("bravais") := "hP", ("holohedry") := "D_6h" ) ],
    ("laue_class") := rec( ("index") := 2, ("schoenflies") := "C_6h" ),
    ("normalizer") := rec(
      ("index") := rec( ("reason") := "continuous-group", ("value") := fail ),
      ("schoenflies") := "D_infh"
    ),
    ("o3_conjugates") := [],
    ("olive") := "Z_6",
    ("orbifold") := "66",
    ("order") := 6,
    ("polar") := true,
    ("principal_axis") := [ 0, 0, 1 ],
    ("product_form") := rec(
      ("count") := rec( ("direct") := 1, ("semidirect") := 0 ),
      ("decomposable") := true,
      ("direct") := [
        rec(
          ("H") := rec(
            ("class_ids") := [ "C3", "C32", "E" ],
            ("class_size") := 1,
            ("node") := "n02",
            ("o3_class") := "C3",
            ("order") := 3,
            ("schoenflies") := "C_3"
          ),
          ("K") := rec(
            ("class_ids") := [ "C2", "E" ],
            ("class_size") := 1,
            ("node") := "n01",
            ("o3_class") := "C2",
            ("order") := 2,
            ("schoenflies") := "C_2"
          ),
          ("symbol") := "C_3 x C_2"
        )
      ],
      ("rotation_subgroup") := rec(
        ("improper_complements") := [],
        ("index") := 1,
        ("node") := "n03",
        ("o3_class") := "C6",
        ("schoenflies") := "C_6"
      ),
      ("semidirect") := []
    ),
    ("rotation_subgroup") := "C_6",
    ("schoenflies") := "C_6",
    ("schur_multiplier") := rec(
      ("invariants") := [],
      ("order") := 1,
      ("other_classes") := 0,
      ("spinor_class") := "trivial"
    ),
    ("symmetry_number") := 6,
    ("type") := "I"
  ),
  ("invariants") := rec(
    ("hilbert_series") := rec( ("denominator") := [ 2, 1, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
    ("polynomial_ring") := false,
    ("polynomials") := [
      rec(
        ("degree") := 1,
        ("generator") := true,
        ("poly") := rec( ("0,0,1") := 1 ),
        ("primary") := true
      ),
      rec(
        ("degree") := 2,
        ("generator") := true,
        ("poly") := rec( ("0,0,2") := 1, ("0,2,0") := 1, ("2,0,0") := 1 ),
        ("primary") := true
      ),
      rec(
        ("degree") := 6,
        ("generator") := true,
        ("poly") := rec( ("0,6,0") := -1, ("2,4,0") := 15, ("4,2,0") := -15, ("6,0,0") := 1 ),
        ("primary") := true
      ),
      rec(
        ("degree") := 6,
        ("generator") := true,
        ("poly") := rec( ("1,5,0") := 3, ("3,3,0") := -10, ("5,1,0") := 3 ),
        ("primary") := false
      )
    ],
    ("vector_pairs") := [
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 3 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 4 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 6 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 7 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 11 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 4 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 8 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 10 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 16 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 6 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 10 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 18 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 7 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 16 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 11 )
        ],
        ("kinds") := [ "polar", "polar" ],
        ("polynomials") := [
          rec(
            ("a") := 1,
            ("b") := 1,
            ("basis") := [
              rec( ("0,1,0;0,1,0") := 1, ("1,0,0;1,0,0") := 1 ),
              rec( ("0,1,0;1,0,0") := -1, ("1,0,0;0,1,0") := 1 ),
              rec( ("0,0,1;0,0,1") := 1 )
            ]
          ),
          rec(
            ("a") := 1,
            ("b") := 2,
            ("basis") := [
              rec( ("0,1,0;0,1,1") := 1, ("1,0,0;1,0,1") := 1 ),
              rec( ("0,1,0;1,0,1") := -1, ("1,0,0;0,1,1") := 1 ),
              rec( ("0,0,1;0,2,0") := 1, ("0,0,1;2,0,0") := 1 ),
              rec( ("0,0,1;0,0,2") := 1 )
            ]
          ),
          rec(
            ("a") := 1,
            ("b") := 3,
            ("basis") := [
              rec(
                ("0,1,0;0,3,0") := 1,
                ("0,1,0;2,1,0") := 1,
                ("1,0,0;1,2,0") := 1,
                ("1,0,0;3,0,0") := 1
              ),
              rec(
                ("0,1,0;1,2,0") := -1,
                ("0,1,0;3,0,0") := -1,
                ("1,0,0;0,3,0") := 1,
                ("1,0,0;2,1,0") := 1
              ),
              rec( ("0,1,0;0,1,2") := 1, ("1,0,0;1,0,2") := 1 ),
              rec( ("0,1,0;1,0,2") := -1, ("1,0,0;0,1,2") := 1 ),
              rec( ("0,0,1;0,2,1") := 1, ("0,0,1;2,0,1") := 1 ),
              rec( ("0,0,1;0,0,3") := 1 )
            ]
          ),
          rec(
            ("a") := 2,
            ("b") := 1,
            ("basis") := [
              rec( ("0,2,0;0,0,1") := 1, ("2,0,0;0,0,1") := 1 ),
              rec( ("0,1,1;0,1,0") := 1, ("1,0,1;1,0,0") := 1 ),
              rec( ("0,1,1;1,0,0") := -1, ("1,0,1;0,1,0") := 1 ),
              rec( ("0,0,2;0,0,1") := 1 )
            ]
          ),
          rec(
            ("a") := 2,
            ("b") := 2,
            ("basis") := [
              rec( ("0,2,0;0,2,0") := 1, ("1,1,0;1,1,0") := 2, ("2,0,0;2,0,0") := 1 ),
              rec(
                ("0,2,0;1,1,0") := -1,
                ("1,1,0;0,2,0") := 1,
                ("1,1,0;2,0,0") := -1,
                ("2,0,0;1,1,0") := 1
              ),
              rec( ("0,2,0;2,0,0") := 1, ("1,1,0;1,1,0") := -2, ("2,0,0;0,2,0") := 1 ),
              rec( ("0,2,0;0,0,2") := 1, ("2,0,0;0,0,2") := 1 ),
              rec( ("0,1,1;0,1,1") := 1, ("1,0,1;1,0,1") := 1 ),
              rec( ("0,1,1;1,0,1") := -1, ("1,0,1;0,1,1") := 1 ),
              rec( ("0,0,2;0,2,0") := 1, ("0,0,2;2,0,0") := 1 ),
              rec( ("0,0,2;0,0,2") := 1 )
            ]
          ),
          rec(
            ("a") := 3,
            ("b") := 1,
            ("basis") := [
              rec(
                ("0,3,0;0,1,0") := 1,
                ("1,2,0;1,0,0") := 1,
                ("2,1,0;0,1,0") := 1,
                ("3,0,0;1,0,0") := 1
              ),
              rec(
                ("0,3,0;1,0,0") := -1,
                ("1,2,0;0,1,0") := 1,
                ("2,1,0;1,0,0") := -1,
                ("3,0,0;0,1,0") := 1
              ),
              rec( ("0,2,1;0,0,1") := 1, ("2,0,1;0,0,1") := 1 ),
              rec( ("0,1,2;0,1,0") := 1, ("1,0,2;1,0,0") := 1 ),
              rec( ("0,1,2;1,0,0") := -1, ("1,0,2;0,1,0") := 1 ),
              rec( ("0,0,3;0,0,1") := 1 )
            ]
          )
        ]
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 3 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 4 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 6 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 7 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 11 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 4 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 8 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 10 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 16 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 6 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 10 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 18 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 7 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 16 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 11 )
        ],
        ("kinds") := [ "polar", "axial" ],
        ("polynomials") := [
          rec(
            ("a") := 1,
            ("b") := 1,
            ("basis") := [
              rec( ("0,1,0;0,1,0") := 1, ("1,0,0;1,0,0") := 1 ),
              rec( ("0,1,0;1,0,0") := -1, ("1,0,0;0,1,0") := 1 ),
              rec( ("0,0,1;0,0,1") := 1 )
            ]
          ),
          rec(
            ("a") := 1,
            ("b") := 2,
            ("basis") := [
              rec( ("0,1,0;0,1,1") := 1, ("1,0,0;1,0,1") := 1 ),
              rec( ("0,1,0;1,0,1") := -1, ("1,0,0;0,1,1") := 1 ),
              rec( ("0,0,1;0,2,0") := 1, ("0,0,1;2,0,0") := 1 ),
              rec( ("0,0,1;0,0,2") := 1 )
            ]
          ),
          rec(
            ("a") := 1,
            ("b") := 3,
            ("basis") := [
              rec(
                ("0,1,0;0,3,0") := 1,
                ("0,1,0;2,1,0") := 1,
                ("1,0,0;1,2,0") := 1,
                ("1,0,0;3,0,0") := 1
              ),
              rec(
                ("0,1,0;1,2,0") := -1,
                ("0,1,0;3,0,0") := -1,
                ("1,0,0;0,3,0") := 1,
                ("1,0,0;2,1,0") := 1
              ),
              rec( ("0,1,0;0,1,2") := 1, ("1,0,0;1,0,2") := 1 ),
              rec( ("0,1,0;1,0,2") := -1, ("1,0,0;0,1,2") := 1 ),
              rec( ("0,0,1;0,2,1") := 1, ("0,0,1;2,0,1") := 1 ),
              rec( ("0,0,1;0,0,3") := 1 )
            ]
          ),
          rec(
            ("a") := 2,
            ("b") := 1,
            ("basis") := [
              rec( ("0,2,0;0,0,1") := 1, ("2,0,0;0,0,1") := 1 ),
              rec( ("0,1,1;0,1,0") := 1, ("1,0,1;1,0,0") := 1 ),
              rec( ("0,1,1;1,0,0") := -1, ("1,0,1;0,1,0") := 1 ),
              rec( ("0,0,2;0,0,1") := 1 )
            ]
          ),
          rec(
            ("a") := 2,
            ("b") := 2,
            ("basis") := [
              rec( ("0,2,0;0,2,0") := 1, ("1,1,0;1,1,0") := 2, ("2,0,0;2,0,0") := 1 ),
              rec(
                ("0,2,0;1,1,0") := -1,
                ("1,1,0;0,2,0") := 1,
                ("1,1,0;2,0,0") := -1,
                ("2,0,0;1,1,0") := 1
              ),
              rec( ("0,2,0;2,0,0") := 1, ("1,1,0;1,1,0") := -2, ("2,0,0;0,2,0") := 1 ),
              rec( ("0,2,0;0,0,2") := 1, ("2,0,0;0,0,2") := 1 ),
              rec( ("0,1,1;0,1,1") := 1, ("1,0,1;1,0,1") := 1 ),
              rec( ("0,1,1;1,0,1") := -1, ("1,0,1;0,1,1") := 1 ),
              rec( ("0,0,2;0,2,0") := 1, ("0,0,2;2,0,0") := 1 ),
              rec( ("0,0,2;0,0,2") := 1 )
            ]
          ),
          rec(
            ("a") := 3,
            ("b") := 1,
            ("basis") := [
              rec(
                ("0,3,0;0,1,0") := 1,
                ("1,2,0;1,0,0") := 1,
                ("2,1,0;0,1,0") := 1,
                ("3,0,0;1,0,0") := 1
              ),
              rec(
                ("0,3,0;1,0,0") := -1,
                ("1,2,0;0,1,0") := 1,
                ("2,1,0;1,0,0") := -1,
                ("3,0,0;0,1,0") := 1
              ),
              rec( ("0,2,1;0,0,1") := 1, ("2,0,1;0,0,1") := 1 ),
              rec( ("0,1,2;0,1,0") := 1, ("1,0,2;1,0,0") := 1 ),
              rec( ("0,1,2;1,0,0") := -1, ("1,0,2;0,1,0") := 1 ),
              rec( ("0,0,3;0,0,1") := 1 )
            ]
          )
        ]
      ),
      rec(
        ("counts") := [
          rec( ("a") := 1, ("b") := 1, ("count") := 3 ),
          rec( ("a") := 1, ("b") := 2, ("count") := 4 ),
          rec( ("a") := 1, ("b") := 3, ("count") := 6 ),
          rec( ("a") := 1, ("b") := 4, ("count") := 7 ),
          rec( ("a") := 1, ("b") := 5, ("count") := 11 ),
          rec( ("a") := 2, ("b") := 1, ("count") := 4 ),
          rec( ("a") := 2, ("b") := 2, ("count") := 8 ),
          rec( ("a") := 2, ("b") := 3, ("count") := 10 ),
          rec( ("a") := 2, ("b") := 4, ("count") := 16 ),
          rec( ("a") := 3, ("b") := 1, ("count") := 6 ),
          rec( ("a") := 3, ("b") := 2, ("count") := 10 ),
          rec( ("a") := 3, ("b") := 3, ("count") := 18 ),
          rec( ("a") := 4, ("b") := 1, ("count") := 7 ),
          rec( ("a") := 4, ("b") := 2, ("count") := 16 ),
          rec( ("a") := 5, ("b") := 1, ("count") := 11 )
        ],
        ("kinds") := [ "axial", "axial" ],
        ("polynomials") := [
          rec(
            ("a") := 1,
            ("b") := 1,
            ("basis") := [
              rec( ("0,1,0;0,1,0") := 1, ("1,0,0;1,0,0") := 1 ),
              rec( ("0,1,0;1,0,0") := -1, ("1,0,0;0,1,0") := 1 ),
              rec( ("0,0,1;0,0,1") := 1 )
            ]
          ),
          rec(
            ("a") := 1,
            ("b") := 2,
            ("basis") := [
              rec( ("0,1,0;0,1,1") := 1, ("1,0,0;1,0,1") := 1 ),
              rec( ("0,1,0;1,0,1") := -1, ("1,0,0;0,1,1") := 1 ),
              rec( ("0,0,1;0,2,0") := 1, ("0,0,1;2,0,0") := 1 ),
              rec( ("0,0,1;0,0,2") := 1 )
            ]
          ),
          rec(
            ("a") := 1,
            ("b") := 3,
            ("basis") := [
              rec(
                ("0,1,0;0,3,0") := 1,
                ("0,1,0;2,1,0") := 1,
                ("1,0,0;1,2,0") := 1,
                ("1,0,0;3,0,0") := 1
              ),
              rec(
                ("0,1,0;1,2,0") := -1,
                ("0,1,0;3,0,0") := -1,
                ("1,0,0;0,3,0") := 1,
                ("1,0,0;2,1,0") := 1
              ),
              rec( ("0,1,0;0,1,2") := 1, ("1,0,0;1,0,2") := 1 ),
              rec( ("0,1,0;1,0,2") := -1, ("1,0,0;0,1,2") := 1 ),
              rec( ("0,0,1;0,2,1") := 1, ("0,0,1;2,0,1") := 1 ),
              rec( ("0,0,1;0,0,3") := 1 )
            ]
          ),
          rec(
            ("a") := 2,
            ("b") := 1,
            ("basis") := [
              rec( ("0,2,0;0,0,1") := 1, ("2,0,0;0,0,1") := 1 ),
              rec( ("0,1,1;0,1,0") := 1, ("1,0,1;1,0,0") := 1 ),
              rec( ("0,1,1;1,0,0") := -1, ("1,0,1;0,1,0") := 1 ),
              rec( ("0,0,2;0,0,1") := 1 )
            ]
          ),
          rec(
            ("a") := 2,
            ("b") := 2,
            ("basis") := [
              rec( ("0,2,0;0,2,0") := 1, ("1,1,0;1,1,0") := 2, ("2,0,0;2,0,0") := 1 ),
              rec(
                ("0,2,0;1,1,0") := -1,
                ("1,1,0;0,2,0") := 1,
                ("1,1,0;2,0,0") := -1,
                ("2,0,0;1,1,0") := 1
              ),
              rec( ("0,2,0;2,0,0") := 1, ("1,1,0;1,1,0") := -2, ("2,0,0;0,2,0") := 1 ),
              rec( ("0,2,0;0,0,2") := 1, ("2,0,0;0,0,2") := 1 ),
              rec( ("0,1,1;0,1,1") := 1, ("1,0,1;1,0,1") := 1 ),
              rec( ("0,1,1;1,0,1") := -1, ("1,0,1;0,1,1") := 1 ),
              rec( ("0,0,2;0,2,0") := 1, ("0,0,2;2,0,0") := 1 ),
              rec( ("0,0,2;0,0,2") := 1 )
            ]
          ),
          rec(
            ("a") := 3,
            ("b") := 1,
            ("basis") := [
              rec(
                ("0,3,0;0,1,0") := 1,
                ("1,2,0;1,0,0") := 1,
                ("2,1,0;0,1,0") := 1,
                ("3,0,0;1,0,0") := 1
              ),
              rec(
                ("0,3,0;1,0,0") := -1,
                ("1,2,0;0,1,0") := 1,
                ("2,1,0;1,0,0") := -1,
                ("3,0,0;0,1,0") := 1
              ),
              rec( ("0,2,1;0,0,1") := 1, ("2,0,1;0,0,1") := 1 ),
              rec( ("0,1,2;0,1,0") := 1, ("1,0,2;1,0,0") := 1 ),
              rec( ("0,1,2;1,0,0") := -1, ("1,0,2;0,1,0") := 1 ),
              rec( ("0,0,3;0,0,1") := 1 )
            ]
          )
        ]
      )
    ]
  ),
  ("level_couplings") := rec(
    ("file") := "data/level_couplings/C6.json.gz",
    ("levels") := [
      rec(
        ("dimension") := 1,
        ("level") := "A",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A", ("multiplicity") := 1 ) ] ),
        ("properties") := rec( ("g_matrix_rank") := 1, ("operator_span") := 1, ("splits_first_order") := rec( ) ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("polar") := rec( ("count") := [ 1, 1, 1, 1, 1 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 1, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("polar") := rec( ("denominator") := [ 1, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 1,
        ("level") := "B",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A", ("multiplicity") := 1 ) ] ),
        ("properties") := rec( ("g_matrix_rank") := 1, ("operator_span") := 1, ("splits_first_order") := rec( ) ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("polar") := rec( ("count") := [ 1, 1, 1, 1, 1 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 1, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("polar") := rec( ("denominator") := [ 1, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 1,
        ("level") := "1E1",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A", ("multiplicity") := 1 ) ] ),
        ("properties") := rec( ("g_matrix_rank") := 1, ("operator_span") := 1, ("splits_first_order") := rec( ) ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("polar") := rec( ("count") := [ 1, 1, 1, 1, 1 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 1, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("polar") := rec( ("denominator") := [ 1, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 1,
        ("level") := "2E1",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A", ("multiplicity") := 1 ) ] ),
        ("properties") := rec( ("g_matrix_rank") := 1, ("operator_span") := 1, ("splits_first_order") := rec( ) ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("polar") := rec( ("count") := [ 1, 1, 1, 1, 1 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 1, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("polar") := rec( ("denominator") := [ 1, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 1,
        ("level") := "1E2",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A", ("multiplicity") := 1 ) ] ),
        ("properties") := rec( ("g_matrix_rank") := 1, ("operator_span") := 1, ("splits_first_order") := rec( ) ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("polar") := rec( ("count") := [ 1, 1, 1, 1, 1 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 1, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("polar") := rec( ("denominator") := [ 1, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 1,
        ("level") := "2E2",
        ("operators") := rec( ("terms") := [ rec( ("irrep") := "A", ("multiplicity") := 1 ) ] ),
        ("properties") := rec( ("g_matrix_rank") := 1, ("operator_span") := 1, ("splits_first_order") := rec( ) ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 1, 1, 1, 1, 1 ] ),
          ("polar") := rec( ("count") := [ 1, 1, 1, 1, 1 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 1, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
          ("polar") := rec( ("denominator") := [ 1, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
        )
      ),
      rec(
        ("dimension") := 3,
        ("level") := "D(1)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A", ("multiplicity") := 3 ),
            rec( ("irrep") := "1E1", ("multiplicity") := 2 ),
            rec( ("irrep") := "1E2", ("multiplicity") := 1 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := 0,
          ("g_matrix_rank") := 3,
          ("operator_span") := 7,
          ("splits_first_order") := rec( ("axial") := [ 0, 1, 2 ], ("polar") := [ 0, 1, 2 ] )
        ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 3, 7, 9, 9, 11 ] ),
          ("polar") := rec( ("count") := [ 3, 7, 9, 9, 11 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 1, 6 ], ("numerator") := [ 3, 4, 2, 0, 2, 4, 3 ] ),
          ("polar") := rec( ("denominator") := [ 1, 6 ], ("numerator") := [ 3, 4, 2, 0, 2, 4, 3 ] )
        )
      ),
      rec(
        ("dimension") := 5,
        ("level") := "D(2)",
        ("operators") := rec(
          ("terms") := [
            rec( ("irrep") := "A", ("multiplicity") := 5 ),
            rec( ("irrep") := "B", ("multiplicity") := 4 ),
            rec( ("irrep") := "1E1", ("multiplicity") := 4 ),
            rec( ("irrep") := "1E2", ("multiplicity") := 4 )
          ]
        ),
        ("properties") := rec(
          ("first_rank_splitting") := 0,
          ("g_matrix_rank") := 3,
          ("operator_span") := 13,
          ("splits_first_order") := rec( ("axial") := [ 0, 1, 2 ], ("polar") := [ 0, 1, 2 ] )
        ),
        ("rows") := rec(
          ("axial") := rec( ("count") := [ 5, 13, 21, 29, 37 ] ),
          ("polar") := rec( ("count") := [ 5, 13, 21, 29, 37 ] )
        ),
        ("series") := rec(
          ("axial") := rec( ("denominator") := [ 1, 6 ], ("numerator") := [ 5, 8, 8, 8, 8, 8, 5 ] ),
          ("polar") := rec( ("denominator") := [ 1, 6 ], ("numerator") := [ 5, 8, 8, 8, 8, 8, 5 ] )
        )
      )
    ]
  ),
  ("orbifold") := rec(
    ("area") := [ 2, 3 ],
    ("cone_points") := [
      rec(
        ("direction") := [ 0, 0, 1 ],
        ("orbit") := 1,
        ("order") := 6,
        ("stabilizer_node") := "n03",
        ("vertex") := 0
      ),
      rec(
        ("direction") := [ 0, 0, -1 ],
        ("orbit") := 1,
        ("order") := 6,
        ("stabilizer_node") := "n03",
        ("vertex") := 1
      )
    ],
    ("cross_cap") := false,
    ("euler_characteristic") := [ 1, 3 ],
    ("generic") := rec( ("orbit") := 0, ("stabilizer_node") := "n00" ),
    ("mirror") := rec( ("reason") := "no-mirror", ("value") := fail ),
    ("orientable") := true,
    ("orientation_space") := rec(
      ("base") := "self",
      ("seifert") := rec(
        ("b") := -2,
        ("base_orientable") := true,
        ("euler_number") := [ 1, 3 ],
        ("fibers") := [
          rec( ("alpha") := 6, ("beta") := 5, ("cone_point") := 0 ),
          rec( ("alpha") := 6, ("beta") := 5, ("cone_point") := 1 )
        ],
        ("first_homology_order") := 12,
        ("genus") := 0
      ),
      ("sheets") := 1
    ),
    ("presentation") := rec(
      ("generators") := [ rec( ("element") := 1, ("side") := 0 ) ],
      ("relators") := [
        rec( ("power") := 6, ("vertex_class") := 0, ("word") := [ [ 0, -1 ] ] ),
        rec( ("power") := 6, ("vertex_class") := 1, ("word") := [ [ 0, 1 ] ] )
      ]
    ),
    ("region") := rec(
      ("angles") := [ [ 1, 3 ], [ 1, 3 ] ],
      ("contains") := rec(
        ("direction") := [ 1/2+2*E(12)+-1*E(12)^3, 1+-1*E(12)+1/2*E(12)^3, 4 ],
        ("element") := 5
      ),
      ("sides") := [
        rec(
          ("element") := 1,
          ("from") := 0,
          ("kind") := "glued",
          ("normal") := [ 0, 1, 0 ],
          ("partner") := 1,
          ("sense") := "reversed",
          ("to") := 1
        ),
        rec(
          ("element") := 5,
          ("from") := 1,
          ("kind") := "glued",
          ("normal") := [ E(12)+-1/2*E(12)^3, -1/2, 0 ],
          ("partner") := 0,
          ("sense") := "reversed",
          ("to") := 0
        )
      ],
      ("vertex_classes") := [
        rec(
          ("angle_sum") := [ 1, 3 ],
          ("order") := 6,
          ("stratum") := "cone point",
          ("vertices") := [ 0 ]
        ),
        rec(
          ("angle_sum") := [ 1, 3 ],
          ("order") := 6,
          ("stratum") := "cone point",
          ("vertices") := [ 1 ]
        )
      ],
      ("vertices") := [ [ 0, 0, 1 ], [ 0, 0, -1 ] ]
    ),
    ("surface") := "sphere",
    ("symbol") := "rotation/C6#/group/orbifold"
  ),
  ("permutation_representations") := rec(
    ("actions") := [
      rec(
        ("class_cycle_types") := [ [ [ 1, 6 ] ], [ [ 6, 1 ] ], [ [ 3, 2 ] ], [ [ 2, 3 ] ], [ [ 3, 2 ] ], [ [ 6, 1 ] ] ],
        ("cosets") := [ 0, 1, 2, 3, 4, 5 ],
        ("degree") := 6,
        ("fixed_dimension") := 3,
        ("images") := [
          [ 0, 1, 2, 3, 4, 5 ],
          [ 1, 2, 3, 4, 5, 0 ],
          [ 2, 3, 4, 5, 0, 1 ],
          [ 3, 4, 5, 0, 1, 2 ],
          [ 4, 5, 0, 1, 2, 3 ],
          [ 5, 0, 1, 2, 3, 4 ]
        ],
        ("seed") := [ 1, 2, 4 ],
        ("shape") := "regular polygon",
        ("subgroup_node") := "n00",
        ("uniform_shapes") := [ "regular polygon" ]
      ),
      rec(
        ("class_cycle_types") := [ [ [ 1, 1 ] ], [ [ 1, 1 ] ], [ [ 1, 1 ] ], [ [ 1, 1 ] ], [ [ 1, 1 ] ], [ [ 1, 1 ] ] ],
        ("cosets") := [ 0 ],
        ("degree") := 1,
        ("fixed_dimension") := 1,
        ("images") := [ [ 0 ], [ 0 ], [ 0 ], [ 0 ], [ 0 ], [ 0 ] ],
        ("seed") := [ 0, 0, 1 ],
        ("shape") := "point",
        ("subgroup_node") := "n03",
        ("uniform_shapes") := []
      )
    ],
    ("figures") := [
      rec(
        ("class_cycle_types") := [ [ [ 1, 6 ] ], [ [ 6, 1 ] ], [ [ 3, 2 ] ], [ [ 2, 3 ] ], [ [ 3, 2 ] ], [ [ 6, 1 ] ] ],
        ("compound") := rec( ("reason") := "not-a-regular-compound", ("value") := fail ),
        ("copies") := [ [ 0 ], [ 1 ], [ 2 ], [ 3 ], [ 4 ], [ 5 ] ],
        ("copies_per_vertex") := 1,
        ("cosets") := [ 0, 1, 2, 3, 4, 5 ],
        ("degree") := 6,
        ("figure") := rec( ("kind") := "point", ("orbit") := 0, ("vector") := [ 1, 2, 4 ] ),
        ("hands") := rec( ("reason") := "one-class-under-the-rotations", ("value") := fail ),
        ("images") := [
          [ 0, 1, 2, 3, 4, 5 ],
          [ 1, 2, 3, 4, 5, 0 ],
          [ 2, 3, 4, 5, 0, 1 ],
          [ 3, 4, 5, 0, 1, 2 ],
          [ 4, 5, 0, 1, 2, 3 ],
          [ 5, 0, 1, 2, 3, 4 ]
        ],
        ("pair_classes") := [
          rec( ("copy") := 0, ("cos") := 1, ("size") := 1 ),
          rec( ("copy") := 1, ("cos") := 37/42, ("size") := 1 ),
          rec( ("copy") := 2, ("cos") := 9/14, ("size") := 1 ),
          rec( ("copy") := 3, ("cos") := 11/21, ("size") := 1 ),
          rec( ("copy") := 4, ("cos") := 9/14, ("size") := 1 ),
          rec( ("copy") := 5, ("cos") := 37/42, ("size") := 1 )
        ],
        ("rank") := 6,
        ("site_node") := "n00",
        ("subgroup_node") := "n00",
        ("vertex_shape") := "regular polygon",
        ("vertices") := [
          [ 1, 2, 4 ],
          [ 1/2+-2*E(12)+E(12)^3, 1+E(12)+-1/2*E(12)^3, 4 ],
          [ -1/2+-2*E(12)+E(12)^3, -1+E(12)+-1/2*E(12)^3, 4 ],
          [ -1, -2, 4 ],
          [ -1/2+2*E(12)+-1*E(12)^3, -1+-1*E(12)+1/2*E(12)^3, 4 ],
          [ 1/2+2*E(12)+-1*E(12)^3, 1+-1*E(12)+1/2*E(12)^3, 4 ]
        ]
      ),
      rec(
        ("class_cycle_types") := [ [ [ 1, 3 ] ], [ [ 3, 1 ] ], [ [ 3, 1 ] ], [ [ 1, 3 ] ], [ [ 3, 1 ] ], [ [ 3, 1 ] ] ],
        ("compound") := rec( ("reason") := "not-a-regular-compound", ("value") := fail ),
        ("copies") := [ [ 0, 1 ], [ 2, 3 ], [ 4, 5 ] ],
        ("copies_per_vertex") := 1,
        ("cosets") := [ 0, 1, 2 ],
        ("degree") := 3,
        ("figure") := rec( ("kind") := "line", ("vector") := [ 1, 2, 0 ] ),
        ("hands") := rec( ("reason") := "one-class-under-the-rotations", ("value") := fail ),
        ("images") := [ [ 0, 1, 2 ], [ 1, 2, 0 ], [ 2, 0, 1 ], [ 0, 1, 2 ], [ 1, 2, 0 ], [ 2, 0, 1 ] ],
        ("pair_classes") := [
          rec( ("copy") := 0, ("cos") := 1, ("size") := 1 ),
          rec( ("copy") := 1, ("cos") := 1/2, ("size") := 1 ),
          rec( ("copy") := 2, ("cos") := 1/2, ("size") := 1 )
        ],
        ("rank") := 3,
        ("site_node") := "n00",
        ("subgroup_node") := "n01",
        ("vertex_shape") := "regular polygon",
        ("vertices") := [
          [ 1, 2, 0 ],
          [ -1, -2, 0 ],
          [ 1/2+-2*E(12)+E(12)^3, 1+E(12)+-1/2*E(12)^3, 0 ],
          [ -1/2+2*E(12)+-1*E(12)^3, -1+-1*E(12)+1/2*E(12)^3, 0 ],
          [ -1/2+-2*E(12)+E(12)^3, -1+E(12)+-1/2*E(12)^3, 0 ],
          [ 1/2+2*E(12)+-1*E(12)^3, 1+-1*E(12)+1/2*E(12)^3, 0 ]
        ]
      ),
      rec(
        ("class_cycle_types") := [ [ [ 1, 2 ] ], [ [ 2, 1 ] ], [ [ 1, 2 ] ], [ [ 2, 1 ] ], [ [ 1, 2 ] ], [ [ 2, 1 ] ] ],
        ("compound") := rec( ("reason") := "not-a-regular-compound", ("value") := fail ),
        ("copies") := [ [ 0, 1, 2 ], [ 3, 4, 5 ] ],
        ("copies_per_vertex") := 1,
        ("cosets") := [ 0, 1 ],
        ("degree") := 2,
        ("figure") := rec(
          ("kind") := "polygon",
          ("points") := [
            [ 1, 2, 0 ],
            [ -1/2+-2*E(12)+E(12)^3, -1+E(12)+-1/2*E(12)^3, 0 ],
            [ -1/2+2*E(12)+-1*E(12)^3, -1+-1*E(12)+1/2*E(12)^3, 0 ]
          ],
          ("shape") := "regular polygon",
          ("vector") := [ 1, 2, 0 ]
        ),
        ("hands") := rec( ("reason") := "one-class-under-the-rotations", ("value") := fail ),
        ("images") := [ [ 0, 1 ], [ 1, 0 ], [ 0, 1 ], [ 1, 0 ], [ 0, 1 ], [ 1, 0 ] ],
        ("pair_classes") := [
          rec( ("copy") := 0, ("shared_vertices") := 3, ("size") := 1 ),
          rec( ("copy") := 1, ("shared_vertices") := 0, ("size") := 1 )
        ],
        ("rank") := 2,
        ("site_node") := "n00",
        ("subgroup_node") := "n02",
        ("vertex_shape") := "regular polygon",
        ("vertices") := [
          [ 1, 2, 0 ],
          [ -1/2+-2*E(12)+E(12)^3, -1+E(12)+-1/2*E(12)^3, 0 ],
          [ -1/2+2*E(12)+-1*E(12)^3, -1+-1*E(12)+1/2*E(12)^3, 0 ],
          [ 1/2+-2*E(12)+E(12)^3, 1+E(12)+-1/2*E(12)^3, 0 ],
          [ -1, -2, 0 ],
          [ 1/2+2*E(12)+-1*E(12)^3, 1+-1*E(12)+1/2*E(12)^3, 0 ]
        ]
      ),
      rec(
        ("class_cycle_types") := [ [ [ 1, 1 ] ], [ [ 1, 1 ] ], [ [ 1, 1 ] ], [ [ 1, 1 ] ], [ [ 1, 1 ] ], [ [ 1, 1 ] ] ],
        ("compound") := rec( ("reason") := "not-a-regular-compound", ("value") := fail ),
        ("copies") := [ [ 0 ] ],
        ("copies_per_vertex") := 1,
        ("cosets") := [ 0 ],
        ("degree") := 1,
        ("figure") := rec( ("kind") := "point", ("orbit") := 1, ("vector") := [ 0, 0, 1 ] ),
        ("hands") := rec( ("reason") := "one-class-under-the-rotations", ("value") := fail ),
        ("images") := [ [ 0 ], [ 0 ], [ 0 ], [ 0 ], [ 0 ], [ 0 ] ],
        ("pair_classes") := [ rec( ("copy") := 0, ("cos") := 1, ("size") := 1 ) ],
        ("rank") := 1,
        ("site_node") := "n03",
        ("subgroup_node") := "n03",
        ("vertex_shape") := rec( ("reason") := "not-a-named-shape", ("value") := fail ),
        ("vertices") := [ [ 0, 0, 1 ] ]
      )
    ],
    ("marks") := rec(
      ("columns") := [ "n00", "n01", "n02", "n03" ],
      ("rows") := [ [ 6, 0, 0, 0 ], [ 3, 3, 0, 0 ], [ 2, 0, 2, 0 ], [ 1, 1, 1, 1 ] ]
    )
  ),
  ("schema") := "point-group-atlas/group/1",
  ("subduction_basis") := rec(
    ("allowed_m") := rec(
      ("modulus") := 6,
      ("residues") := [
        rec( ("even") := [ 0 ], ("irrep") := "A", ("irrep_id") := "A", ("odd") := [ 0 ] ),
        rec( ("even") := [ 3 ], ("irrep") := "B", ("irrep_id") := "B", ("odd") := [ 3 ] ),
        rec( ("even") := [ 1 ], ("irrep") := "1E_1", ("irrep_id") := "1E1", ("odd") := [ 1 ] ),
        rec( ("even") := [ 5 ], ("irrep") := "2E_1", ("irrep_id") := "2E1", ("odd") := [ 5 ] ),
        rec( ("even") := [ 2 ], ("irrep") := "1E_2", ("irrep_id") := "1E2", ("odd") := [ 2 ] ),
        rec( ("even") := [ 4 ], ("irrep") := "2E_2", ("irrep_id") := "2E2", ("odd") := [ 4 ] )
      ]
    ),
    ("closed_form") := rec(
      ("abelian_index") := 1,
      ("abelian_part") := "C_N",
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
      ("flip") := rec( ("reason") := "not-defined-for-family", ("value") := fail ),
      ("multiplicity") := [
        rec(
          ("even") := "n_6(J,0)",
          ("irrep") := "A",
          ("irrep_id") := "A",
          ("odd") := "n_6(J,0)"
        ),
        rec(
          ("even") := "n_6(J,3)",
          ("irrep") := "B",
          ("irrep_id") := "B",
          ("odd") := "n_6(J,3)"
        ),
        rec(
          ("even") := "n_6(J,1)",
          ("irrep") := "1E_1",
          ("irrep_id") := "1E1",
          ("odd") := "n_6(J,1)"
        ),
        rec(
          ("even") := "n_6(J,1)",
          ("irrep") := "2E_1",
          ("irrep_id") := "2E1",
          ("odd") := "n_6(J,1)"
        ),
        rec(
          ("even") := "n_6(J,2)",
          ("irrep") := "1E_2",
          ("irrep_id") := "1E2",
          ("odd") := "n_6(J,2)"
        ),
        rec(
          ("even") := "n_6(J,2)",
          ("irrep") := "2E_2",
          ("irrep_id") := "2E2",
          ("odd") := "n_6(J,2)"
        )
      ],
      ("parity_label_map") := rec(
        ("1E_1") := "1E_1",
        ("1E_2") := "1E_2",
        ("2E_1") := "2E_1",
        ("2E_2") := "2E_2",
        ("A") := "A",
        ("B") := "B"
      ),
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
          ("irrep") := "A",
          ("irrep_id") := "A",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 0,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("dim") := 1,
          ("irrep") := "A",
          ("irrep_id") := "A",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 0,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("dim") := 1,
          ("irrep") := "1E_1",
          ("irrep_id") := "1E1",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 1,
          ("dim") := 1,
          ("irrep") := "2E_1",
          ("irrep_id") := "2E1",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := -1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("dim") := 1,
          ("irrep") := "A",
          ("irrep_id") := "A",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 0,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("dim") := 1,
          ("irrep") := "1E_1",
          ("irrep_id") := "1E1",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("dim") := 1,
          ("irrep") := "2E_1",
          ("irrep_id") := "2E1",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := -1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("dim") := 1,
          ("irrep") := "1E_2",
          ("irrep_id") := "1E2",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 2,
          ("dim") := 1,
          ("irrep") := "2E_2",
          ("irrep_id") := "2E2",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := -2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("dim") := 1,
          ("irrep") := "A",
          ("irrep_id") := "A",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 0,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("dim") := 1,
          ("irrep") := "B",
          ("irrep_id") := "B",
          ("kappa") := 1,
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
          ("irrep") := "B",
          ("irrep_id") := "B",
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
          ("irrep") := "1E_1",
          ("irrep_id") := "1E1",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("dim") := 1,
          ("irrep") := "2E_1",
          ("irrep_id") := "2E1",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := -1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("dim") := 1,
          ("irrep") := "1E_2",
          ("irrep_id") := "1E2",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 3,
          ("dim") := 1,
          ("irrep") := "2E_2",
          ("irrep_id") := "2E2",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := -2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("dim") := 1,
          ("irrep") := "A",
          ("irrep_id") := "A",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 0,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("dim") := 1,
          ("irrep") := "B",
          ("irrep_id") := "B",
          ("kappa") := 1,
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
          ("irrep") := "B",
          ("irrep_id") := "B",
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
          ("J") := 4,
          ("dim") := 1,
          ("irrep") := "1E_1",
          ("irrep_id") := "1E1",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("dim") := 1,
          ("irrep") := "2E_1",
          ("irrep_id") := "2E1",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := -1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("dim") := 1,
          ("irrep") := "1E_2",
          ("irrep_id") := "1E2",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("dim") := 1,
          ("irrep") := "1E_2",
          ("irrep_id") := "1E2",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_m") := -4,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("dim") := 1,
          ("irrep") := "2E_2",
          ("irrep_id") := "2E2",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := -2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 4,
          ("dim") := 1,
          ("irrep") := "2E_2",
          ("irrep_id") := "2E2",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_m") := 4,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("dim") := 1,
          ("irrep") := "A",
          ("irrep_id") := "A",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 0,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("dim") := 1,
          ("irrep") := "B",
          ("irrep_id") := "B",
          ("kappa") := 1,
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
          ("irrep") := "B",
          ("irrep_id") := "B",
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
          ("irrep") := "1E_1",
          ("irrep_id") := "1E1",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("dim") := 1,
          ("irrep") := "1E_1",
          ("irrep_id") := "1E1",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_m") := -5,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("dim") := 1,
          ("irrep") := "2E_1",
          ("irrep_id") := "2E1",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := -1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("dim") := 1,
          ("irrep") := "2E_1",
          ("irrep_id") := "2E1",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_m") := 5,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("m") := 5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("dim") := 1,
          ("irrep") := "1E_2",
          ("irrep_id") := "1E2",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("dim") := 1,
          ("irrep") := "1E_2",
          ("irrep_id") := "1E2",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_m") := -4,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("dim") := 1,
          ("irrep") := "2E_2",
          ("irrep_id") := "2E2",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := -2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 5,
          ("dim") := 1,
          ("irrep") := "2E_2",
          ("irrep_id") := "2E2",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_m") := 4,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("dim") := 1,
          ("irrep") := "A",
          ("irrep_id") := "A",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 0,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("dim") := 1,
          ("irrep") := "A",
          ("irrep_id") := "A",
          ("kappa") := 2,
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
          ("irrep") := "A",
          ("irrep_id") := "A",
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
          ("irrep") := "B",
          ("irrep_id") := "B",
          ("kappa") := 1,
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
          ("irrep") := "B",
          ("irrep_id") := "B",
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
          ("irrep") := "1E_1",
          ("irrep_id") := "1E1",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("dim") := 1,
          ("irrep") := "1E_1",
          ("irrep_id") := "1E1",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_m") := -5,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("dim") := 1,
          ("irrep") := "2E_1",
          ("irrep_id") := "2E1",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := -1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("dim") := 1,
          ("irrep") := "2E_1",
          ("irrep_id") := "2E1",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_m") := 5,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("m") := 5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("dim") := 1,
          ("irrep") := "1E_2",
          ("irrep_id") := "1E2",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("dim") := 1,
          ("irrep") := "1E_2",
          ("irrep_id") := "1E2",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_m") := -4,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("dim") := 1,
          ("irrep") := "2E_2",
          ("irrep_id") := "2E2",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := -2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 6,
          ("dim") := 1,
          ("irrep") := "2E_2",
          ("irrep_id") := "2E2",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_m") := 4,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("dim") := 1,
          ("irrep") := "A",
          ("irrep_id") := "A",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 0,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("dim") := 1,
          ("irrep") := "A",
          ("irrep_id") := "A",
          ("kappa") := 2,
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
          ("J") := 7,
          ("dim") := 1,
          ("irrep") := "A",
          ("irrep_id") := "A",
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
          ("irrep") := "B",
          ("irrep_id") := "B",
          ("kappa") := 1,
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
          ("irrep") := "B",
          ("irrep_id") := "B",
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
          ("irrep") := "1E_1",
          ("irrep_id") := "1E1",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("dim") := 1,
          ("irrep") := "1E_1",
          ("irrep_id") := "1E1",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_m") := -5,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("dim") := 1,
          ("irrep") := "1E_1",
          ("irrep_id") := "1E1",
          ("kappa") := 3,
          ("kind") := "single_ket",
          ("seed_m") := 7,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("dim") := 1,
          ("irrep") := "2E_1",
          ("irrep_id") := "2E1",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := -1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("dim") := 1,
          ("irrep") := "2E_1",
          ("irrep_id") := "2E1",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_m") := 5,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("m") := 5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("dim") := 1,
          ("irrep") := "2E_1",
          ("irrep_id") := "2E1",
          ("kappa") := 3,
          ("kind") := "single_ket",
          ("seed_m") := -7,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("m") := -7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("dim") := 1,
          ("irrep") := "1E_2",
          ("irrep_id") := "1E2",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("dim") := 1,
          ("irrep") := "1E_2",
          ("irrep_id") := "1E2",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_m") := -4,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("dim") := 1,
          ("irrep") := "2E_2",
          ("irrep_id") := "2E2",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := -2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 7,
          ("dim") := 1,
          ("irrep") := "2E_2",
          ("irrep_id") := "2E2",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_m") := 4,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "A",
          ("irrep_id") := "A",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 0,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "A",
          ("irrep_id") := "A",
          ("kappa") := 2,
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
          ("irrep") := "A",
          ("irrep_id") := "A",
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
          ("irrep") := "B",
          ("irrep_id") := "B",
          ("kappa") := 1,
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
          ("irrep") := "B",
          ("irrep_id") := "B",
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
          ("irrep") := "1E_1",
          ("irrep_id") := "1E1",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "1E_1",
          ("irrep_id") := "1E1",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_m") := -5,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "1E_1",
          ("irrep_id") := "1E1",
          ("kappa") := 3,
          ("kind") := "single_ket",
          ("seed_m") := 7,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "2E_1",
          ("irrep_id") := "2E1",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := -1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "2E_1",
          ("irrep_id") := "2E1",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_m") := 5,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("m") := 5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "2E_1",
          ("irrep_id") := "2E1",
          ("kappa") := 3,
          ("kind") := "single_ket",
          ("seed_m") := -7,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("m") := -7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "1E_2",
          ("irrep_id") := "1E2",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "1E_2",
          ("irrep_id") := "1E2",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_m") := -4,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "1E_2",
          ("irrep_id") := "1E2",
          ("kappa") := 3,
          ("kind") := "single_ket",
          ("seed_m") := 8,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 8 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "2E_2",
          ("irrep_id") := "2E2",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := -2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "2E_2",
          ("irrep_id") := "2E2",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_m") := 4,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 8,
          ("dim") := 1,
          ("irrep") := "2E_2",
          ("irrep_id") := "2E2",
          ("kappa") := 3,
          ("kind") := "single_ket",
          ("seed_m") := -8,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -8 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "A",
          ("irrep_id") := "A",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 0,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "A",
          ("irrep_id") := "A",
          ("kappa") := 2,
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
          ("irrep") := "A",
          ("irrep_id") := "A",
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
          ("irrep") := "B",
          ("irrep_id") := "B",
          ("kappa") := 1,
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
          ("irrep") := "B",
          ("irrep_id") := "B",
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
          ("irrep") := "B",
          ("irrep_id") := "B",
          ("kappa") := 3,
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
          ("irrep") := "B",
          ("irrep_id") := "B",
          ("kappa") := 4,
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
          ("irrep") := "1E_1",
          ("irrep_id") := "1E1",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "1E_1",
          ("irrep_id") := "1E1",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_m") := -5,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "1E_1",
          ("irrep_id") := "1E1",
          ("kappa") := 3,
          ("kind") := "single_ket",
          ("seed_m") := 7,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "2E_1",
          ("irrep_id") := "2E1",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := -1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "2E_1",
          ("irrep_id") := "2E1",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_m") := 5,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("m") := 5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "2E_1",
          ("irrep_id") := "2E1",
          ("kappa") := 3,
          ("kind") := "single_ket",
          ("seed_m") := -7,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("m") := -7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "1E_2",
          ("irrep_id") := "1E2",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "1E_2",
          ("irrep_id") := "1E2",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_m") := -4,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "1E_2",
          ("irrep_id") := "1E2",
          ("kappa") := 3,
          ("kind") := "single_ket",
          ("seed_m") := 8,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 8 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "2E_2",
          ("irrep_id") := "2E2",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := -2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "2E_2",
          ("irrep_id") := "2E2",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_m") := 4,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 9,
          ("dim") := 1,
          ("irrep") := "2E_2",
          ("irrep_id") := "2E2",
          ("kappa") := 3,
          ("kind") := "single_ket",
          ("seed_m") := -8,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -8 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "A",
          ("irrep_id") := "A",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 0,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 0 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "A",
          ("irrep_id") := "A",
          ("kappa") := 2,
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
          ("irrep") := "A",
          ("irrep_id") := "A",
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
          ("irrep") := "B",
          ("irrep_id") := "B",
          ("kappa") := 1,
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
          ("irrep") := "B",
          ("irrep_id") := "B",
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
          ("irrep") := "B",
          ("irrep_id") := "B",
          ("kappa") := 3,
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
          ("irrep") := "B",
          ("irrep_id") := "B",
          ("kappa") := 4,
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
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "1E_1",
          ("irrep_id") := "1E1",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "1E_1",
          ("irrep_id") := "1E1",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_m") := -5,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "1E_1",
          ("irrep_id") := "1E1",
          ("kappa") := 3,
          ("kind") := "single_ket",
          ("seed_m") := 7,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "2E_1",
          ("irrep_id") := "2E1",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := -1,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("m") := -1 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "2E_1",
          ("irrep_id") := "2E1",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_m") := 5,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("m") := 5 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "2E_1",
          ("irrep_id") := "2E1",
          ("kappa") := 3,
          ("kind") := "single_ket",
          ("seed_m") := -7,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := -1, ("m") := -7 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "1E_2",
          ("irrep_id") := "1E2",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := 2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "1E_2",
          ("irrep_id") := "1E2",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_m") := -4,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "1E_2",
          ("irrep_id") := "1E2",
          ("kappa") := 3,
          ("kind") := "single_ket",
          ("seed_m") := 8,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 8 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "1E_2",
          ("irrep_id") := "1E2",
          ("kappa") := 4,
          ("kind") := "single_ket",
          ("seed_m") := -10,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -10 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "2E_2",
          ("irrep_id") := "2E2",
          ("kappa") := 1,
          ("kind") := "single_ket",
          ("seed_m") := -2,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -2 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "2E_2",
          ("irrep_id") := "2E2",
          ("kappa") := 2,
          ("kind") := "single_ket",
          ("seed_m") := 4,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 4 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "2E_2",
          ("irrep_id") := "2E2",
          ("kappa") := 3,
          ("kind") := "single_ket",
          ("seed_m") := -8,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := -8 ) ], ("mu") := 1 ) ]
        ),
        rec(
          ("J") := 10,
          ("dim") := 1,
          ("irrep") := "2E_2",
          ("irrep_id") := "2E2",
          ("kappa") := 4,
          ("kind") := "single_ket",
          ("seed_m") := 10,
          ("vectors") := [ rec( ("components") := [ rec( ("e") := 1, ("m") := 10 ) ], ("mu") := 1 ) ]
        )
      ],
      ("vector_count") := 121
    ),
    ("generating_function") := rec(
      ("denominator") := [ 1, 6 ],
      ("numerators") := [
        rec(
          ("coefficients") := [ 1, 0, 0, 0, 0, 0, 1 ],
          ("irrep") := "A",
          ("irrep_id") := "A"
        ),
        rec( ("coefficients") := [ 0, 0, 0, 2 ], ("irrep") := "B", ("irrep_id") := "B" ),
        rec(
          ("coefficients") := [ 0, 1, 0, 0, 0, 1 ],
          ("irrep") := "1E_1",
          ("irrep_id") := "1E1"
        ),
        rec(
          ("coefficients") := [ 0, 1, 0, 0, 0, 1 ],
          ("irrep") := "2E_1",
          ("irrep_id") := "2E1"
        ),
        rec( ("coefficients") := [ 0, 0, 1, 0, 1 ], ("irrep") := "1E_2", ("irrep_id") := "1E2" ),
        rec( ("coefficients") := [ 0, 0, 1, 0, 1 ], ("irrep") := "2E_2", ("irrep_id") := "2E2" )
      ]
    ),
    ("status") := "closed-form"
  ),
  ("subduction_embeddings") := rec(
    ("alternative_table_count") := 2,
    ("count") := 4,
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
        ("normalizer_order") := 6,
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
            ("irrep") := "A",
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
            ("irrep") := "B",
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
            ("irrep") := "1E1",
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
            ("irrep") := "2E1",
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
            ("irrep") := "1E2",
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
            ("irrep") := "2E2",
            ("terms") := [ rec( ("irrep") := "A", ("multiplicity") := 1 ) ]
          )
        ],
        ("subgroup") := rec( ("index") := 6, ("o3_class") := "C1", ("order") := 1, ("schoenflies") := "C_1" ),
        ("transversal") := [ 0, 1, 2, 3, 4, 5 ]
      ),
      rec(
        ("class_size") := 1,
        ("elements") := [ 0, 3 ],
        ("id") := "n01",
        ("monomorphism") := rec(
          ("count") := 1,
          ("determined") := true,
          ("distinct_subductions") := 1,
          ("map") := [ 0, 3 ],
          ("setting") := [
            rec(
              ("g_class") := "C2",
              ("g_index") := 3,
              ("g_symbol") := "C_2",
              ("h_index") := 1,
              ("h_symbol") := "C_2"
            )
          ]
        ),
        ("normal") := true,
        ("normalizer_order") := 6,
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
            ("irrep") := "A",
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
            ("irrep") := "B",
            ("terms") := [ rec( ("irrep") := "B", ("multiplicity") := 1 ) ]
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
            ("irrep") := "1E1",
            ("terms") := [ rec( ("irrep") := "B", ("multiplicity") := 1 ) ]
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
            ("irrep") := "2E1",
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
            ("irrep") := "1E2",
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
            ("irrep") := "2E2",
            ("terms") := [ rec( ("irrep") := "A", ("multiplicity") := 1 ) ]
          )
        ],
        ("subgroup") := rec( ("index") := 3, ("o3_class") := "C2", ("order") := 2, ("schoenflies") := "C_2" ),
        ("transversal") := [ 0, 1, 2 ]
      ),
      rec(
        ("alternative_settings") := [
          rec(
            ("map") := [ 0, 4, 2 ],
            ("setting") := [
              rec(
                ("g_class") := "C32",
                ("g_index") := 4,
                ("g_symbol") := "C_3^2",
                ("h_index") := 1,
                ("h_symbol") := "C_3"
              )
            ],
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
                ("irrep") := "A",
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
                ("irrep") := "B",
                ("terms") := [ rec( ("irrep") := "A", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "2E1",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "1E1",
                ("terms") := [ rec( ("irrep") := "2E1", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "1E1",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "2E1",
                ("terms") := [ rec( ("irrep") := "1E1", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "1E1",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "1E2",
                ("terms") := [ rec( ("irrep") := "1E1", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "2E1",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "2E2",
                ("terms") := [ rec( ("irrep") := "2E1", ("multiplicity") := 1 ) ]
              )
            ]
          )
        ],
        ("class_size") := 1,
        ("elements") := [ 0, 2, 4 ],
        ("id") := "n02",
        ("monomorphism") := rec(
          ("count") := 2,
          ("determined") := false,
          ("distinct_subductions") := 2,
          ("map") := [ 0, 2, 4 ],
          ("setting") := [
            rec(
              ("g_class") := "C3",
              ("g_index") := 2,
              ("g_symbol") := "C_3",
              ("h_index") := 1,
              ("h_symbol") := "C_3"
            )
          ]
        ),
        ("normal") := true,
        ("normalizer_order") := 6,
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
            ("irrep") := "A",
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
            ("irrep") := "B",
            ("terms") := [ rec( ("irrep") := "A", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "1E1",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "1E1",
            ("terms") := [ rec( ("irrep") := "1E1", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "2E1",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "2E1",
            ("terms") := [ rec( ("irrep") := "2E1", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "2E1",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "1E2",
            ("terms") := [ rec( ("irrep") := "2E1", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "1E1",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "2E2",
            ("terms") := [ rec( ("irrep") := "1E1", ("multiplicity") := 1 ) ]
          )
        ],
        ("subgroup") := rec( ("index") := 2, ("o3_class") := "C3", ("order") := 3, ("schoenflies") := "C_3" ),
        ("transversal") := [ 0, 1 ]
      ),
      rec(
        ("alternative_settings") := [
          rec(
            ("map") := [ 0, 5, 4, 3, 2, 1 ],
            ("setting") := [
              rec(
                ("g_class") := "C65",
                ("g_index") := 5,
                ("g_symbol") := "C_6^5",
                ("h_index") := 1,
                ("h_symbol") := "C_6"
              )
            ],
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
                ("irrep") := "A",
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
                ("irrep") := "B",
                ("terms") := [ rec( ("irrep") := "B", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "2E1",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "1E1",
                ("terms") := [ rec( ("irrep") := "2E1", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "1E1",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "2E1",
                ("terms") := [ rec( ("irrep") := "1E1", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "2E2",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "1E2",
                ("terms") := [ rec( ("irrep") := "2E2", ("multiplicity") := 1 ) ]
              ),
              rec(
                ("blocks") := [
                  rec(
                    ("N") := 1,
                    ("irrep") := "1E2",
                    ("kappa") := 1,
                    ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                    ("separation") := "unique"
                  )
                ],
                ("dim") := 1,
                ("irrep") := "2E2",
                ("terms") := [ rec( ("irrep") := "1E2", ("multiplicity") := 1 ) ]
              )
            ]
          )
        ],
        ("class_size") := 1,
        ("elements") := [ 0, 1, 2, 3, 4, 5 ],
        ("id") := "n03",
        ("monomorphism") := rec(
          ("count") := 2,
          ("determined") := false,
          ("distinct_subductions") := 2,
          ("map") := [ 0, 1, 2, 3, 4, 5 ],
          ("setting") := [
            rec(
              ("g_class") := "C6",
              ("g_index") := 1,
              ("g_symbol") := "C_6",
              ("h_index") := 1,
              ("h_symbol") := "C_6"
            )
          ]
        ),
        ("normal") := true,
        ("normalizer_order") := 6,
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
            ("irrep") := "A",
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
            ("irrep") := "B",
            ("terms") := [ rec( ("irrep") := "B", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "1E1",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "1E1",
            ("terms") := [ rec( ("irrep") := "1E1", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "2E1",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "2E1",
            ("terms") := [ rec( ("irrep") := "2E1", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "1E2",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "1E2",
            ("terms") := [ rec( ("irrep") := "1E2", ("multiplicity") := 1 ) ]
          ),
          rec(
            ("blocks") := [
              rec(
                ("N") := 1,
                ("irrep") := "2E2",
                ("kappa") := 1,
                ("partners") := [ rec( ("mu") := 1, ("terms") := [ rec( ("e") := 1, ("i") := 1 ) ] ) ],
                ("separation") := "unique"
              )
            ],
            ("dim") := 1,
            ("irrep") := "2E2",
            ("terms") := [ rec( ("irrep") := "2E2", ("multiplicity") := 1 ) ]
          )
        ],
        ("subgroup") := rec( ("index") := 1, ("o3_class") := "C6", ("order") := 6, ("schoenflies") := "C_6" ),
        ("transversal") := [ 0 ]
      )
    ],
    ("embeddings_with_alternative_settings") := 2
  ),
  ("subduction_o3") := rec(
    ("J_max_tabulated") := 20,
    ("domain") := "integer J",
    ("embedding") := rec( ("id") := "C_6/standard" ),
    ("parities") := rec(
      ("g") := rec(
        ("increment") := rec( ("1E1") := 2, ("1E2") := 2, ("2E1") := 2, ("2E2") := 2, ("A") := 2, ("B") := 2 ),
        ("residues") := [
          rec( ("1E1") := 0, ("1E2") := 0, ("2E1") := 0, ("2E2") := 0, ("A") := 1, ("B") := 0 ),
          rec( ("1E1") := 1, ("1E2") := 0, ("2E1") := 1, ("2E2") := 0, ("A") := 1, ("B") := 0 ),
          rec( ("1E1") := 1, ("1E2") := 1, ("2E1") := 1, ("2E2") := 1, ("A") := 1, ("B") := 0 ),
          rec( ("1E1") := 1, ("1E2") := 1, ("2E1") := 1, ("2E2") := 1, ("A") := 1, ("B") := 2 ),
          rec( ("1E1") := 1, ("1E2") := 2, ("2E1") := 1, ("2E2") := 2, ("A") := 1, ("B") := 2 ),
          rec( ("1E1") := 2, ("1E2") := 2, ("2E1") := 2, ("2E2") := 2, ("A") := 1, ("B") := 2 )
        ],
        ("table") := [
          rec( ("1E1") := 0, ("1E2") := 0, ("2E1") := 0, ("2E2") := 0, ("A") := 1, ("B") := 0 ),
          rec( ("1E1") := 1, ("1E2") := 0, ("2E1") := 1, ("2E2") := 0, ("A") := 1, ("B") := 0 ),
          rec( ("1E1") := 1, ("1E2") := 1, ("2E1") := 1, ("2E2") := 1, ("A") := 1, ("B") := 0 ),
          rec( ("1E1") := 1, ("1E2") := 1, ("2E1") := 1, ("2E2") := 1, ("A") := 1, ("B") := 2 ),
          rec( ("1E1") := 1, ("1E2") := 2, ("2E1") := 1, ("2E2") := 2, ("A") := 1, ("B") := 2 ),
          rec( ("1E1") := 2, ("1E2") := 2, ("2E1") := 2, ("2E2") := 2, ("A") := 1, ("B") := 2 ),
          rec( ("1E1") := 2, ("1E2") := 2, ("2E1") := 2, ("2E2") := 2, ("A") := 3, ("B") := 2 ),
          rec( ("1E1") := 3, ("1E2") := 2, ("2E1") := 3, ("2E2") := 2, ("A") := 3, ("B") := 2 ),
          rec( ("1E1") := 3, ("1E2") := 3, ("2E1") := 3, ("2E2") := 3, ("A") := 3, ("B") := 2 ),
          rec( ("1E1") := 3, ("1E2") := 3, ("2E1") := 3, ("2E2") := 3, ("A") := 3, ("B") := 4 ),
          rec( ("1E1") := 3, ("1E2") := 4, ("2E1") := 3, ("2E2") := 4, ("A") := 3, ("B") := 4 ),
          rec( ("1E1") := 4, ("1E2") := 4, ("2E1") := 4, ("2E2") := 4, ("A") := 3, ("B") := 4 ),
          rec( ("1E1") := 4, ("1E2") := 4, ("2E1") := 4, ("2E2") := 4, ("A") := 5, ("B") := 4 ),
          rec( ("1E1") := 5, ("1E2") := 4, ("2E1") := 5, ("2E2") := 4, ("A") := 5, ("B") := 4 ),
          rec( ("1E1") := 5, ("1E2") := 5, ("2E1") := 5, ("2E2") := 5, ("A") := 5, ("B") := 4 ),
          rec( ("1E1") := 5, ("1E2") := 5, ("2E1") := 5, ("2E2") := 5, ("A") := 5, ("B") := 6 ),
          rec( ("1E1") := 5, ("1E2") := 6, ("2E1") := 5, ("2E2") := 6, ("A") := 5, ("B") := 6 ),
          rec( ("1E1") := 6, ("1E2") := 6, ("2E1") := 6, ("2E2") := 6, ("A") := 5, ("B") := 6 ),
          rec( ("1E1") := 6, ("1E2") := 6, ("2E1") := 6, ("2E2") := 6, ("A") := 7, ("B") := 6 ),
          rec( ("1E1") := 7, ("1E2") := 6, ("2E1") := 7, ("2E2") := 6, ("A") := 7, ("B") := 6 ),
          rec( ("1E1") := 7, ("1E2") := 7, ("2E1") := 7, ("2E2") := 7, ("A") := 7, ("B") := 6 )
        ]
      ),
      ("u") := rec(
        ("increment") := rec( ("1E1") := 2, ("1E2") := 2, ("2E1") := 2, ("2E2") := 2, ("A") := 2, ("B") := 2 ),
        ("residues") := [
          rec( ("1E1") := 0, ("1E2") := 0, ("2E1") := 0, ("2E2") := 0, ("A") := 1, ("B") := 0 ),
          rec( ("1E1") := 1, ("1E2") := 0, ("2E1") := 1, ("2E2") := 0, ("A") := 1, ("B") := 0 ),
          rec( ("1E1") := 1, ("1E2") := 1, ("2E1") := 1, ("2E2") := 1, ("A") := 1, ("B") := 0 ),
          rec( ("1E1") := 1, ("1E2") := 1, ("2E1") := 1, ("2E2") := 1, ("A") := 1, ("B") := 2 ),
          rec( ("1E1") := 1, ("1E2") := 2, ("2E1") := 1, ("2E2") := 2, ("A") := 1, ("B") := 2 ),
          rec( ("1E1") := 2, ("1E2") := 2, ("2E1") := 2, ("2E2") := 2, ("A") := 1, ("B") := 2 )
        ],
        ("table") := [
          rec( ("1E1") := 0, ("1E2") := 0, ("2E1") := 0, ("2E2") := 0, ("A") := 1, ("B") := 0 ),
          rec( ("1E1") := 1, ("1E2") := 0, ("2E1") := 1, ("2E2") := 0, ("A") := 1, ("B") := 0 ),
          rec( ("1E1") := 1, ("1E2") := 1, ("2E1") := 1, ("2E2") := 1, ("A") := 1, ("B") := 0 ),
          rec( ("1E1") := 1, ("1E2") := 1, ("2E1") := 1, ("2E2") := 1, ("A") := 1, ("B") := 2 ),
          rec( ("1E1") := 1, ("1E2") := 2, ("2E1") := 1, ("2E2") := 2, ("A") := 1, ("B") := 2 ),
          rec( ("1E1") := 2, ("1E2") := 2, ("2E1") := 2, ("2E2") := 2, ("A") := 1, ("B") := 2 ),
          rec( ("1E1") := 2, ("1E2") := 2, ("2E1") := 2, ("2E2") := 2, ("A") := 3, ("B") := 2 ),
          rec( ("1E1") := 3, ("1E2") := 2, ("2E1") := 3, ("2E2") := 2, ("A") := 3, ("B") := 2 ),
          rec( ("1E1") := 3, ("1E2") := 3, ("2E1") := 3, ("2E2") := 3, ("A") := 3, ("B") := 2 ),
          rec( ("1E1") := 3, ("1E2") := 3, ("2E1") := 3, ("2E2") := 3, ("A") := 3, ("B") := 4 ),
          rec( ("1E1") := 3, ("1E2") := 4, ("2E1") := 3, ("2E2") := 4, ("A") := 3, ("B") := 4 ),
          rec( ("1E1") := 4, ("1E2") := 4, ("2E1") := 4, ("2E2") := 4, ("A") := 3, ("B") := 4 ),
          rec( ("1E1") := 4, ("1E2") := 4, ("2E1") := 4, ("2E2") := 4, ("A") := 5, ("B") := 4 ),
          rec( ("1E1") := 5, ("1E2") := 4, ("2E1") := 5, ("2E2") := 4, ("A") := 5, ("B") := 4 ),
          rec( ("1E1") := 5, ("1E2") := 5, ("2E1") := 5, ("2E2") := 5, ("A") := 5, ("B") := 4 ),
          rec( ("1E1") := 5, ("1E2") := 5, ("2E1") := 5, ("2E2") := 5, ("A") := 5, ("B") := 6 ),
          rec( ("1E1") := 5, ("1E2") := 6, ("2E1") := 5, ("2E2") := 6, ("A") := 5, ("B") := 6 ),
          rec( ("1E1") := 6, ("1E2") := 6, ("2E1") := 6, ("2E2") := 6, ("A") := 5, ("B") := 6 ),
          rec( ("1E1") := 6, ("1E2") := 6, ("2E1") := 6, ("2E2") := 6, ("A") := 7, ("B") := 6 ),
          rec( ("1E1") := 7, ("1E2") := 6, ("2E1") := 7, ("2E2") := 6, ("A") := 7, ("B") := 6 ),
          rec( ("1E1") := 7, ("1E2") := 7, ("2E1") := 7, ("2E2") := 7, ("A") := 7, ("B") := 6 )
        ]
      )
    ),
    ("period") := 6
  ),
  ("subgroup_lattice") := rec(
    ("counts") := rec(
      ("g_classes") := 4,
      ("g_classes_by_order") := rec( ("1") := 1, ("2") := 1, ("3") := 1, ("6") := 1 ),
      ("o3_classes") := 4,
      ("o3_classes_by_order") := rec( ("1") := 1, ("2") := 1, ("3") := 1, ("6") := 1 ),
      ("subgroups") := 4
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
          ("upper_elements") := [ 0, 3 ]
        )
      ),
      rec(
        ("embeddings_in_upper") := 1,
        ("index") := 3,
        ("lower") := "n00",
        ("upper") := "n02",
        ("witness") := rec(
          ("conjugator") := 0,
          ("conjugator_symbol") := "E",
          ("lower_elements") := [ 0 ],
          ("lower_poles") := [ rec( ("kind") := "none" ) ],
          ("lower_symbols") := [ "E" ],
          ("upper_elements") := [ 0, 2, 4 ]
        )
      ),
      rec(
        ("embeddings_in_upper") := 1,
        ("index") := 3,
        ("lower") := "n01",
        ("upper") := "n03",
        ("witness") := rec(
          ("conjugator") := 0,
          ("conjugator_symbol") := "E",
          ("lower_elements") := [ 0, 3 ],
          ("lower_poles") := [
            rec( ("kind") := "none" ),
            rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" )
          ],
          ("lower_symbols") := [ "E", "C_2" ],
          ("upper_elements") := [ 0, 1, 2, 3, 4, 5 ]
        )
      ),
      rec(
        ("embeddings_in_upper") := 1,
        ("index") := 2,
        ("lower") := "n02",
        ("upper") := "n03",
        ("witness") := rec(
          ("conjugator") := 0,
          ("conjugator_symbol") := "E",
          ("lower_elements") := [ 0, 2, 4 ],
          ("lower_poles") := [
            rec( ("kind") := "none" ),
            rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
            rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" )
          ],
          ("lower_symbols") := [ "E", "C_3", "C_3^2" ],
          ("upper_elements") := [ 0, 1, 2, 3, 4, 5 ]
        )
      )
    ],
    ("nodes") := [
      rec(
        ("centralizer") := rec( ("elements") := [ 0, 1, 2, 3, 4, 5 ], ("node") := "n03" ),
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
        ("index") := 6,
        ("normal") := true,
        ("normalizer") := rec( ("elements") := [ 0, 1, 2, 3, 4, 5 ], ("node") := "n03" ),
        ("normalizer_order") := 6,
        ("o3_class") := "C1",
        ("o3_schoenflies") := "C_1",
        ("order") := 1
      ),
      rec(
        ("centralizer") := rec( ("elements") := [ 0, 1, 2, 3, 4, 5 ], ("node") := "n03" ),
        ("class_size") := 1,
        ("embedding") := rec(
          ("kind") := "G-conjugacy class of subgroups",
          ("members") := [
            rec( ("conjugator") := 0, ("conjugator_symbol") := "E", ("elements") := [ 0, 3 ] )
          ],
          ("representative") := rec(
            ("class_ids") := [ "C2", "E" ],
            ("elements") := [ 0, 3 ],
            ("poles") := [
              rec( ("kind") := "none" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" )
            ],
            ("symbols") := [ "E", "C_2" ]
          )
        ),
        ("id") := "n01",
        ("index") := 3,
        ("normal") := true,
        ("normalizer") := rec( ("elements") := [ 0, 1, 2, 3, 4, 5 ], ("node") := "n03" ),
        ("normalizer_order") := 6,
        ("o3_class") := "C2",
        ("o3_schoenflies") := "C_2",
        ("order") := 2
      ),
      rec(
        ("centralizer") := rec( ("elements") := [ 0, 1, 2, 3, 4, 5 ], ("node") := "n03" ),
        ("class_size") := 1,
        ("embedding") := rec(
          ("kind") := "G-conjugacy class of subgroups",
          ("members") := [
            rec( ("conjugator") := 0, ("conjugator_symbol") := "E", ("elements") := [ 0, 2, 4 ] )
          ],
          ("representative") := rec(
            ("class_ids") := [ "C3", "C32", "E" ],
            ("elements") := [ 0, 2, 4 ],
            ("poles") := [
              rec( ("kind") := "none" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" )
            ],
            ("symbols") := [ "E", "C_3", "C_3^2" ]
          )
        ),
        ("id") := "n02",
        ("index") := 2,
        ("normal") := true,
        ("normalizer") := rec( ("elements") := [ 0, 1, 2, 3, 4, 5 ], ("node") := "n03" ),
        ("normalizer_order") := 6,
        ("o3_class") := "C3",
        ("o3_schoenflies") := "C_3",
        ("order") := 3
      ),
      rec(
        ("centralizer") := rec( ("elements") := [ 0, 1, 2, 3, 4, 5 ], ("node") := "n03" ),
        ("class_size") := 1,
        ("embedding") := rec(
          ("kind") := "G-conjugacy class of subgroups",
          ("members") := [
            rec(
              ("conjugator") := 0,
              ("conjugator_symbol") := "E",
              ("elements") := [ 0, 1, 2, 3, 4, 5 ]
            )
          ],
          ("representative") := rec(
            ("class_ids") := [ "C2", "C3", "C32", "C6", "C65", "E" ],
            ("elements") := [ 0, 1, 2, 3, 4, 5 ],
            ("poles") := [
              rec( ("kind") := "none" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" ),
              rec( ("cartesian") := [ 0, 0, 1 ], ("kind") := "axis" )
            ],
            ("symbols") := [ "E", "C_6", "C_3", "C_2", "C_3^2", "C_6^5" ]
          )
        ),
        ("id") := "n03",
        ("index") := 1,
        ("normal") := true,
        ("normalizer") := rec( ("elements") := [ 0, 1, 2, 3, 4, 5 ], ("node") := "n03" ),
        ("normalizer_order") := 6,
        ("o3_class") := "C6",
        ("o3_schoenflies") := "C_6",
        ("order") := 6
      )
    ]
  ),
  ("vector_series") := [
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "A",
      ("series") := rec(
        ("axial") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "B",
      ("series") := rec(
        ("axial") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "1E1",
      ("series") := rec(
        ("axial") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "2E1",
      ("series") := rec(
        ("axial") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "1E2",
      ("series") := rec(
        ("axial") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec( ("1,1") := 3, ("1,2") := 4, ("1,3") := 6, ("2,1") := 4, ("2,2") := 8, ("3,1") := 6 ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "2E2",
      ("series") := rec(
        ("axial") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] ),
        ("polar") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 1, 0, 0, 0, 0, 0, 1 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 19,
            ("1,2") := 32,
            ("1,3") := 48,
            ("2,1") := 32,
            ("2,2") := 60,
            ("3,1") := 48
          ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 19,
            ("1,2") := 32,
            ("1,3") := 48,
            ("2,1") := 32,
            ("2,2") := 60,
            ("3,1") := 48
          ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 19,
            ("1,2") := 32,
            ("1,3") := 48,
            ("2,1") := 32,
            ("2,2") := 60,
            ("3,1") := 48
          ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "D(1)",
      ("series") := rec(
        ("axial") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 3, 4, 2, 0, 2, 4, 3 ] ),
        ("polar") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 3, 4, 2, 0, 2, 4, 3 ] )
      )
    ),
    rec(
      ("bivariate") := [
        rec(
          ("counts") := rec(
            ("1,1") := 39,
            ("1,2") := 76,
            ("1,3") := 126,
            ("2,1") := 76,
            ("2,2") := 152,
            ("3,1") := 126
          ),
          ("vectors") := [ "polar", "polar" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 39,
            ("1,2") := 76,
            ("1,3") := 126,
            ("2,1") := 76,
            ("2,2") := 152,
            ("3,1") := 126
          ),
          ("vectors") := [ "polar", "axial" ]
        ),
        rec(
          ("counts") := rec(
            ("1,1") := 39,
            ("1,2") := 76,
            ("1,3") := 126,
            ("2,1") := 76,
            ("2,2") := 152,
            ("3,1") := 126
          ),
          ("vectors") := [ "axial", "axial" ]
        )
      ],
      ("level") := "D(2)",
      ("series") := rec(
        ("axial") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 5, 8, 8, 8, 8, 8, 5 ] ),
        ("polar") := rec( ("denominator") := [ 1, 2, 6 ], ("numerator") := [ 5, 8, 8, 8, 8, 8, 5 ] )
      )
    )
  ]
);
