"""Extension of all T14 words with 19 rainbows to the 18-square."""
from inside import examine
from patch import orbits
from weighted import archive


def main():
    words = [w for w,n in archive().items() if sum(n.values())==19]
    oriented = sorted(v for orbit in orbits(words,14) for v in orbit)
    assert len(oriented)==len(set(oriented))==19182
    for off in [(0,0),(5,0)]:
        rest,count = examine(oriented,14,18,False,off)
        print("origin",off,"surviving",len(rest),"additions",count,flush=True)
        assert not rest


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    main()
