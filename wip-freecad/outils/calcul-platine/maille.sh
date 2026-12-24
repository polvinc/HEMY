#!/bin/zsh
# maille.sh <cas> <h> : tet10 meshes of the saddle part and of the jaw
G=/Applications/FreeCAD.app/Contents/Resources/bin/gmsh; cd "${0:h}"; n=$1; h=$2; X=36; Z=19.45; [[ $n == v20 ]] && { X=30; Z=17.45; }
for p in p m; do cat > ${n}_${p}_$h.geo <<E
SetFactory("OpenCASCADE"); Merge "${n}_$p.brep"; Physical Volume("V")={1};
Field[1]=Cylinder; Field[1].VIn=$h; Field[1].VOut=5; Field[1].Radius=13.8; Field[1].XCenter=$X; Field[1].YCenter=38; Field[1].ZCenter=$Z; Field[1].XAxis=0; Field[1].YAxis=15; Field[1].ZAxis=0;
Field[2]=Distance; Field[3]=Box; Field[3].VIn=2.6; Field[3].VOut=5; Field[3].XMin=$X-18; Field[3].XMax=$X+18; Field[3].YMin=18; Field[3].YMax=52; Field[3].ZMin=0; Field[3].ZMax=40;
Field[4]=Min; Field[4].FieldsList={1,3}; Background Field=4; Mesh.MeshSizeExtendFromBoundary=0; Mesh.MeshSizeFromPoints=0; Mesh.MeshSizeFromCurvature=14; Mesh.MeshSizeMin=0.35; Mesh.ElementOrder=2; Mesh.HighOrderOptimize=1; Mesh.Algorithm3D=1; General.NumThreads=3;
E
sed -i '' 's/Field\[2\]=Distance; //' ${n}_${p}_$h.geo
$G -3 -format inp -o ${n}_${p}_$h.msh.inp ${n}_${p}_$h.geo > ${n}_${p}_$h.log 2>&1 & done; wait; grep -h "nodes\|Error" ${n}_[pm]_$h.log | tail -2
