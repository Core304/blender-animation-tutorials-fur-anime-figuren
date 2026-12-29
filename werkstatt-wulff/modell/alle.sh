#!/bin/bash
# formt alle Figuren, vier gleichzeitig
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
printf '%s\n' ${@:-lars kuehl sebastian erhan jona finn kuzey gino eitel mueser} | xargs -P4 -I{} sh -c 'python3 figuren.py {} && cd .. && python3 modell/leicht.py {}'
