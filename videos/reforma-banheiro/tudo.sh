for i in 0 1 2 3; do node render.cjs f 1 $i 2058 4 & done; wait; ls fr/f_*.jpg | wc -l
