// Simultaneous midpoint join on the digit prefixes. Input is prepared by axis_search.py.
#include "finite_curve.hpp"

#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>

constexpr int good_levels = 7;
constexpr int levels = 2 + good_levels;
constexpr int depth_cap = 4;
constexpr int state_stride = 32;

struct Item {
    std::array<std::uint16_t, levels> key;
    int index;
};
struct Edge { int code, child; };
struct Node { int lower, upper, edges_begin, edges_end; };

int power(int p, int a) {
    int result = 1;
    while (a-- > 0) result *= p;
    return result;
}

int valuation(int x, int p) {
    int result = 0;
    while (x && x % p == 0) {
        ++result;
        x /= p;
    }
    return result;
}

int digits(int p, int r, int n) {
    if (r == 0 || r >= depth_cap) return 0;
    return p == 2 ? std::min(5, 4*r+2*valuation(n,2)) : 3;
}

struct Local {
    int p, n, modulus, scale;
    std::array<int,3> logs, cusp;
    std::vector<int> state_by_log;

    void prepare() {
        const int M = modulus / scale;
        state_by_log.reserve(M);
        for (int l = 0; l < M; ++l) {
            int r = l ? std::min(depth_cap, valuation(l,p)) : depth_cap;
            int k = digits(p,r,n);
            int unit_squared_inverse = 0;
            if (k) {
                int m = power(p,k), u = l / power(p,r) % m;
                int inverse = 1;
                while (u * inverse % m != 1) ++inverse;
                unit_squared_inverse = inverse * inverse % m;
            }
            state_by_log.push_back(r*state_stride+unit_squared_inverse);
        }
    }

    int state(const Label& k) const {
        int f = 0, l = 0;
        for (int i=0;i<3;++i) {
            f += cusp[i]*k[i];
            l += logs[i]*k[i];
        }
        if (f % p) return 0;
        l = (l % modulus + modulus) % modulus;
        if (l % scale) throw std::runtime_error("log divisibility");
        return state_by_log[l / scale];
    }
};

struct Join {
    int n, key_count;
    bool show_keys;
    Local local2, local3;
    std::array<int,good_levels> small;
    std::array<int,2> large;
    std::vector<Label> labels;
    std::vector<Item> keys;
    std::array<std::vector<int>,2> residues;
    std::vector<Node> nodes;
    std::vector<Edge> edges;
    std::array<std::uint64_t,3> count{};

    int tree(int lo, int hi, int depth) {
        int id = static_cast<int>(nodes.size());
        nodes.push_back({lo, hi, 0, 0});
        if (depth == key_count) return id;
        std::array<Edge,224> children;
        int num = 0;
        for (int start = lo; start < hi;) {
            int code = keys[start].key[depth], end = start+1;
            while (end < hi && keys[end].key[depth] == code) ++end;
            if (num == static_cast<int>(children.size())) throw std::runtime_error("too many children");
            children[num++] = {code, tree(start,end,depth+1)};
            start = end;
        }
        nodes[id].edges_begin = static_cast<int>(edges.size());
        edges.insert(edges.end(),children.begin(),children.begin()+num);
        nodes[id].edges_end = static_cast<int>(edges.size());
        return id;
    }

    int child(const Node& node, int code) const {
        auto lo = edges.begin()+node.edges_begin, hi = edges.begin()+node.edges_end;
        auto found = std::lower_bound(lo,hi,code,[](Edge e,int k){return e.code<k;});
        return found != hi && found->code == code ? found->child : -1;
    }

    void emit(int a, int b, int c) {
        if (a == b || b == c) return;
        ++count[0];
        for (int s=0;s<2;++s) {
            if (!passes(residues[s][a],residues[s][b],residues[s][c],large[s])) return;
            ++count[s+1];
        }
        if (a>c) std::swap(a,c);
        std::cout << "hit " << n;
        for (int index : {a,b,c}) for (int v : labels[index]) std::cout << ' ' << v;
        std::cout << '\n';
    }

    void visit(int a, int b, int c, int depth) {
        const Node& A=nodes[a];
        const Node& B=nodes[b];
        const Node& C=nodes[c];
        if (depth == key_count) {
            for (int i=A.lower;i<A.upper;++i)
                for (int k=a==c ? i+1 : C.lower;k<C.upper;++k)
                    for (int j=B.lower;j<B.upper;++j)
                        emit(keys[i].index,keys[j].index,keys[k].index);
            return;
        }
        for (int i=A.edges_begin;i<A.edges_end;++i) {
            const Edge& x=edges[i];
            for (int k=a==c ? i : C.edges_begin;k<C.edges_end;++k) {
                const Edge& z=edges[k];
                if (depth<2) {
                    int r=x.code/state_stride;
                    if (r!=z.code/state_stride) continue;
                    int p=depth==0 ? 2 : 3;
                    int modulus=power(p,digits(p,r,n)), offset=r*state_stride;
                    int s=(x.code+z.code-2*offset)%modulus;
                    if (p==2 && modulus>1) {
                        if (s%2) continue;
                        for (int v : {s/2,s/2+modulus/2}) {
                            int w=child(B,offset+v);
                            if (w>=0) visit(x.child,w,z.child,depth+1);
                        }
                    } else {
                        int w=child(B,offset+midpoint(0,s,modulus));
                        if (w>=0) visit(x.child,w,z.child,depth+1);
                    }
                } else {
                    int p=small[depth-2];
                    int target;
                    if (x.code==p || z.code==p) {
                        if (x.code!=p || z.code!=p) continue;
                        target=p;
                    } else target=midpoint(x.code,z.code,p);
                    int w=child(B,target);
                    if (w>=0) visit(x.child,w,z.child,depth+1);
                }
            }
        }
    }

    std::vector<int> coordinates(int p, int radius,
                                 const std::array<std::string,3>& xs,
                                 const std::array<std::string,3>& ys) const {
        Curve curve{n,p};
        std::array<std::vector<Point>,3> table;
        for (int i=0;i<3;++i) table[i]=curve.multiples(curve.read(xs[i],ys[i]),radius);
        std::vector<int> result;
        result.reserve(labels.size());
        for (std::size_t i=0;i<labels.size();) {
            int a=labels[i][0], b=labels[i][1];
            Point base=curve.add(table[0][radius+a],table[1][radius+b]);
            do {
                result.push_back(static_cast<int>(curve.add(base,table[2][radius+labels[i][2]]).x));
                ++i;
            } while (i<labels.size() && labels[i][0]==a && labels[i][1]==b);
        }
        return result;
    }

    void run(int R, const std::array<std::string,3>& xs, const std::array<std::string,3>& ys) {
        local2.prepare();
        local3.prepare();
        for (int a=0;a<=R;++a)
            for (int b=a ? -R : 0;b<=R;++b)
                for (int c=(a||b) ? -R : 1;c<=R;++c)
                    labels.push_back({a,b,c});
        keys.resize(labels.size());
        for (std::size_t i=0;i<labels.size();++i) {
            keys[i].index=static_cast<int>(i);
            keys[i].key[0]=local2.state(labels[i]);
            keys[i].key[1]=local3.state(labels[i]);
        }
        for (int q=0;q<good_levels;++q) {
            int p=small[q];
            auto x=coordinates(p,R,xs,ys);
            for (std::size_t i=0;i<x.size();++i) keys[i].key[q+2]=x[i]>=0 ? x[i] : p;
        }
        for (int q=0;q<2;++q) residues[q]=coordinates(large[q],R,xs,ys);
        if (show_keys) {
            for (const auto& item : keys) {
                std::cout << "key " << n << ' ' << item.index;
                for (auto v : item.key) std::cout << ' ' << v;
                for (const auto& r : residues) std::cout << ' ' << r[item.index];
                std::cout << '\n';
            }
            return;
        }
        std::sort(keys.begin(),keys.end(),[](const Item& a,const Item& b){return a.key < b.key;});
        tree(0,static_cast<int>(keys.size()),0);
        visit(0,0,0,0);
        std::cout << "case " << n << ' ' << labels.size();
        for (auto v : count) std::cout << ' ' << v;
        std::cout << std::endl;
    }
};

int main(int argc,char** argv) {
    if (argc<2 || argc>3) return 2;
    int R=std::stoi(argv[1]);
    bool show_keys = argc==3 && std::string(argv[2])=="keys";
    int key_count = argc==3 && !show_keys ? std::stoi(argv[2]) : levels;
    if (R<1 || R>160 || key_count<2 || key_count>levels) return 2;
    int n;
    while (std::cin >> n) {
        Join run;
        run.n=n;
        run.key_count=key_count;
        run.show_keys=show_keys;
        std::array<std::string,3> x,y;
        for (int i=0;i<3;++i) if (!(std::cin>>x[i]>>y[i])) return 2;
        for (auto [loc,p] : {std::pair{&run.local2,2},std::pair{&run.local3,3}}) {
            loc->p=p;
            loc->n=n;
            if (!(std::cin>>loc->modulus>>loc->scale)) return 2;
            for (int& v : loc->logs) if (!(std::cin>>v)) return 2;
            for (int& v : loc->cusp) if (!(std::cin>>v)) return 2;
        }
        for (int& q : run.small) if (!(std::cin>>q) || q%8!=3 || n%q==0) return 2;
        for (int& q : run.large) if (!(std::cin>>q) || n%q==0) return 2;
        run.run(R,x,y);
    }
    return std::cin.eof() ? 0 : 2;
}
