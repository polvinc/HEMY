// chol <K.bin> <B.bin> <X.bin> : sparse Cholesky (Accelerate), many right-hand sides
#include <Accelerate/Accelerate.h>
#include <cstdio>
#include <vector>
#include <ctime>
using namespace std; template<class T> void rd(FILE*f,vector<T>&v,size_t n){v.resize(n); if(fread(v.data(),sizeof(T),n,f)!=n){puts("lecture");exit(1);}}
int main(int c,char**a){ FILE*f=fopen(a[1],"rb"); long h[2]; fread(h,8,2,f); vector<long> cs; vector<int> ri; vector<double> v; rd(f,cs,h[0]+1); rd(f,ri,h[1]); rd(f,v,h[1]); fclose(f);
 SparseMatrix_Double A; A.structure.rowCount=A.structure.columnCount=(int)h[0]; A.structure.columnStarts=cs.data(); A.structure.rowIndices=ri.data(); A.structure.blockSize=1; SparseAttributes_t at={}; at.kind=SparseSymmetric; at.triangle=SparseLowerTriangle; A.structure.attributes=at; A.data=v.data();
 auto F=SparseFactor(SparseFactorizationCholesky,A); if(F.status!=SparseStatusOK){printf("echec %d\n",(int)F.status);return 2;}
 f=fopen(a[2],"rb"); long m[3]; fread(m,8,3,f); vector<long> bp; vector<int> bi,rw; vector<double> bv; rd(f,bp,m[0]+1); rd(f,bi,m[1]); rd(f,bv,m[1]); rd(f,rw,m[2]); fclose(f); long n=h[0],ch=96; f=fopen(a[3],"wb");
 for(long q=0;q<m[0];q+=ch){ long k=min(ch,m[0]-q); vector<double> B(n*k,0.); for(long j=0;j<k;j++) for(long p=bp[q+j];p<bp[q+j+1];p++) B[j*n+bi[p]]+=bv[p]; DenseMatrix_Double X; X.rowCount=(int)n; X.columnCount=(int)k; X.columnStride=(int)n; X.attributes={}; X.data=B.data(); SparseSolve(F,X);
  if(m[2]) for(long j=0;j<k;j++){ vector<double> r(m[2]); for(long i=0;i<m[2];i++) r[i]=B[j*n+rw[i]]; fwrite(r.data(),8,m[2],f);} else fwrite(B.data(),8,B.size(),f); }
 fclose(f); puts("ok"); }
