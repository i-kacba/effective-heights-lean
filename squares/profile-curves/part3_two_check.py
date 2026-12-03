"""Interpolate each Kummer map from affine addition and recheck all branch witnesses."""
from functools import cache
from flint import nmod_poly

p=65537
x=nmod_poly([0,1],p)

@cache
def kummer(n):
    k=n*n
    values=nmod_poly([],p)
    van=nmod_poly([1],p)
    for a in range(2,p):
        h=(a**3-a)%p
        old,y=a,1
        for m in range(1,n):
            if m>1 and old==a: break
            slope=(3*a*a-1)*pow(2*h,-1,p) if m==1 else (y-1)*pow(old-a,-1,p)
            old=(h*slope*slope-old-a)%p
            y=(slope*(a-old)-1)%p
        else:
            c=(old-int(values(a)))*pow(int(van(a)),-1,p)%p
            values+=c*van
            van*=x-a
            if van.degree()>2*k: break
    r,s=van,values
    d,e=nmod_poly([],p),nmod_poly([1],p)
    while s.degree()>k:
        q,rem=divmod(r,s)
        r,s,d,e=s,rem,e,d-q*e
    assert (s.degree(),e.degree())==(k,k-1)
    return s,e

def run(a,b,w,v,h,N,genus,first,ratio):
    A,B=kummer(a)
    C,D=kummer(b)
    f,g=w*A*D+v*C*B,h*B*D
    blocks=[(f+j*g)//(x+j) for j in (0,-1,1)]
    prod=blocks[0]*blocks[1]*blocks[2]
    assert prod.degree()==3*N and prod.gcd(prod.derivative()).degree()==0
    assert all(int(prod(i)) for i in (0,1,-1))
    # Coefficient in (1-z^4)^deg P(x(z)) computed in F_p[z]/z^5.
    I=256  # square root of -1 mod 65537
    z4=x**5
    scale=1-x**4
    xarg=-2*I*x*x
    val=(prod[0]*scale.pow_mod(3*N,z4)+prod[1]*xarg*scale.pow_mod(3*N-1,z4)
         +prod[2]*xarg*xarg*scale.pow_mod(3*N-2,z4))%z4
    assert int(val[4]/val[0])==first and int(prod(1)/prod(0))==ratio
    assert first and ratio!=pow(2,3*N,p)
    assert (len(blocks[0].coeffs())-1)//4-1==genus
    print(a,b,genus,first,ratio)

if __name__=="__main__":
    for row in [(7,5,2,-1,1,72,17,541,4096),(7,1,1,1,2,48,11,12637,256),
                (7,13,2,-1,1,216,53,33758,16),(17,7,2,-1,1,336,83,51575,65281),
                (17,13,2,-1,1,456,113,20254,4096),(7,17,2,-1,1,336,83,48123,65281),
                (17,7,1,1,2,336,83,65009,65281)]:
        run(*row)

