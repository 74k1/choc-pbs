# choc_pbs.py: PBS-inspired low-profile keycaps for Kailh Choc v1 switches. Writes step/ and stl/ next to this file.
# Millimetres, x to the right, y to the rear, z = 0 is the seat on the switch stem.
import cadquery as cq,math,os
PITCH,GAP=(18.0,17.0),.5                 # key spacing, gap between two caps
SKIRT,SIDE,FRONT=-1.1,2.0,1.5            # lower edge; height of the left and right edge, of the front and rear edge
CENTRE=dict(normal=1.2,homing=.9,convex=1.9,bar=1.2,dot=1.2)     # height of the middle = material above the stem
CURVE,EDGE,DROP=4.0,.5,1.11              # radius of the curved sides, rounding of the upper edge, convex caps: middle to front edge
INNER=1.0                                # radius of the inside corner of the ISO enter
MARK=-5.0                                # finger mark: distance to the middle of the cap
BAR,DOT=(3.4,.6,.4),(0,1.0,.45)          # length without the round ends, radius, height above the surface
ROOM=(7.5,7.1)                           # half size of the room for the switch
WALL,RIB,CELL=1.3,1.0,18.0               # large caps: outer wall, ribs, longest pocket between two ribs
STAB2,STAB6=12.0,38.0                    # Kailh stabilisers for Choc v1, 2u and 6.25u: middle of the cap to the stem
CROSS,BOSS=(4.35,4.15,1.1,.2),(3.0,-1.8) # socket for the stabiliser (stem: 4.2 x 4.0, arms 1.0): lengths, width, upper end; outer radius, lower end
V=cq.Vector
box=lambda x0,x1,y0,y1,z0,z1:cq.Workplane('XY').box(x1-x0,y1-y0,z1-z0,centered=False).translate((x0,y0,z0))
def corners(w,h):     # plan of the cap, counterclockwise. w = 'iso': 1.5u above 1.25u, the switch is in the middle of the 1.25u part
    p,q=PITCH; g=GAP/2
    if w=='iso': r,l,k,b=.625*p-g,-.875*p+g,-.625*p+g,q-g; return [(k,-b),(r,-b),(r,b),(l,b),(l,g),(k,g)]
    a,b=w*p/2-g,h*q/2-g; return [(-a,-b),(a,-b),(a,b),(-a,b)]
def outline(P,d,r,z):     # the plan, d smaller on each side, corner radius r
    o=[]; t=[]
    for i,c in enumerate(P):
        u,v=(((e[0]-s[0])/math.dist(s,e),(e[1]-s[1])/math.dist(s,e)) for s,e in((P[i-1],c),(c,P[(i+1)%len(P)])))
        q=r if u[0]*v[1]>u[1]*v[0] else INNER; x,y=c[0]-d*(u[1]+v[1]),c[1]+d*(u[0]+v[0]); k=q*(1-2**-.5); t.append([V(x-q*u[0],y-q*u[1],z),V(x+k*(v[0]-u[0]),y+k*(v[1]-u[1]),z),V(x+q*v[0],y+q*v[1],z)])
    for i,c in enumerate(t): o+=[cq.Edge.makeLine(t[i-1][2],c[0]),cq.Edge.makeThreePointArc(*c)]
    return cq.Wire.assembleEdges(o)
def shape(P,kind):     # outside of the cap
    X,Y=zip(*P); a,b=(max(X)-min(X))/2,(max(Y)-min(Y))/2; m=(max(X)+min(X))/2; c=CENTRE[kind]
    inset=lambda h:CURVE-math.sqrt(CURVE**2-h*h)
    body=cq.Solid.makeLoft([outline(P,inset(h),.75+.6*h,SKIRT+h) for h in(0,.8,1.6,2.4,3.4)])
    s,f=(0,-DROP/b**2) if kind=='convex' else ((SIDE-c)/(a-1.5)**2,(FRONT-c)/(b-1.5)**2)
    top=lambda x,y:c+s*x*x+f*y*y-.6*s*f*x*x*y*y
    n=24; face=cq.Face.makeSplineApprox([[V(m+x,y,top(x,y)) for y in[(b+1)*(2*j/n-1) for j in range(n+1)]] for x in[(a+1)*(2*i/n-1) for i in range(n+1)]],tol=.002,minDeg=2,maxDeg=5)
    body=body.cut(cq.Solid.extrudeLinear(face,V(0,0,9)))
    seat=min(body.Faces(),key=lambda q:q.distance(cq.Vertex.makeVertex(0,0,top(-m,0))))
    return body.fillet(EDGE,seat.Edges())
def pockets(w,h):     # rooms around the switch: x0, x1, y0, y1
    P=corners(w,h); X,Y=zip(*P); x,y=ROOM[0]+RIB,ROOM[1]+RIB; o=[]
    if w=='iso': return [(min(X)+WALL,max(X)-WALL,y,max(Y)-WALL),(min(X)+WALL,-x,GAP/2+WALL,ROOM[1]),(P[0][0]+WALL,max(X)-WALL,min(Y)+WALL,-y)]
    for start,end,side,turn in((x,max(X)-WALL,max(Y)-WALL,0),(y,max(Y)-WALL,max(X)-WALL,1)):
        if end-start<2: continue
        n=math.ceil((end-start)/CELL); l=(end-start+RIB)/n
        for i in range(n):
            p,q=start+i*l,start+(i+1)*l-RIB
            for r in((p,q),(-q,-p)): o.append((-side,side,*r) if turn else (*r,-side,side))
    return o
def cap(w,h,kind):
    # room for the switch housing at full travel: not smaller than in the KEA cap, sloped only at the front and rear
    room=cq.Workplane('YZ').polyline([(-7.1,-5),(7.1,-5),(7.1,-.6),(6.5,0),(-6.5,0),(-7.1,-.6)]).close().extrude(ROOM[0],both=True).intersect(cq.Workplane('XY').box(2*ROOM[0],2*ROOM[1],12).edges('|Z').fillet(.6))
    prong=cq.Workplane('XY').box(1.15,2.95,3.2,centered=(True,True,False)).faces('<Z').edges().chamfer(.2).translate((0,0,-3.0))     # KEA: 1.15 x 2.95 x 3.0, 5.71 apart
    c=cq.Workplane('XY').newObject([shape(corners(w,h),kind)]).cut(room)
    for p in pockets(w,h): c=c.cut(box(*p,-5,0).edges('|Z').fillet(.6))
    for x in(-2.855,2.855): c=c.union(prong.translate((x,0,0)))
    if w=='iso' or max(w,h)>=2:
        tall=w=='iso' or h>w; d=STAB2 if tall or w<=3 else STAB6; l,b,t,z=CROSS
        for s in(-d,d):
            at=(0,s,0) if tall else (s,0,0); u,v=(b,l) if tall else (l,b)
            c=c.union(cq.Workplane('XY').circle(BOSS[0]).extrude(.1-BOSS[1]).translate((0,0,BOSS[1])).translate(at)).cut(box(-u/2,u/2,-t/2,t/2,-5,z).union(box(-t/2,t/2,-v/2,v/2,-5,z)).translate(at))
    if kind in('bar','dot'):
        l,r,h=dict(bar=BAR,dot=DOT)[kind]; z=c.intersect(cq.Workplane('XY').box(.05,.05,20).translate((0,MARK,0))).val().BoundingBox().zmax+h-r
        if l: c=c.union(cq.Workplane('YZ').circle(r).extrude(l/2,both=True).translate((0,MARK,z)))
        for x in {-l/2,l/2}: c=c.union(cq.Workplane('XY').sphere(r).translate((x,MARK,z)))
    return c.faces(cq.selectors.BoxSelector((-7,-6,-.05),(7,6,.05))).edges(cq.selectors.BoxSelector((-3.6,-1.7,-.05),(3.6,1.7,.05))).fillet(.2)
SIZES=[(f'{w:g}u',w,1) for w in(1,1.25,1.5,1.75,2,2.25,2.75,3,6,6.25,7)]+[('2u-vertical',1,2),('iso-enter','iso',2)]
SET=[('1u-'+k,1,1,k) for k in('homing','bar','dot')]+[(n+e,w,h,k) for n,w,h in SIZES for e,k in(('','normal'),('-convex','convex'))]
if __name__=='__main__':
    out=os.path.dirname(os.path.abspath(__file__))
    for name,w,h,kind in SET:
        c=cap(w,h,kind); q=c.val().BoundingBox(); assert c.val().isValid() and len(c.solids().vals())==1,name
        cq.exporters.export(c,f'{out}/step/{name}.step'); c.val().exportStl(f'{out}/stl/{name}.stl',tolerance=.005,angularTolerance=.15,relative=False)
        print(f'{name}: {q.xlen:.2f} x {q.ylen:.2f} mm, height without the stem {q.zmax-SKIRT:.2f}, {c.val().Volume()*1.01/1000:.2f} g in nylon',flush=True)
